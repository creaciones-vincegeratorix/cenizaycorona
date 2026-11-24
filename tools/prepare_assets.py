#!/usr/bin/env python3
"""prepare_assets.py — Comprime renders y BGM al árbol `game/` para compilar.

Lo ejecuta `build.sh` dentro de la imagen Docker `renpy-assets` (ffmpeg,
ImageMagick, pngquant, optipng). Los resultados NUNCA se suben a git: se
regeneran en cada compilación desde las fuentes de `guion/`.

Entradas
  guion/render/renders/<modelo>/<escena>/<escena>-vNN.png   escenas (1024x1024)
  guion/render/renders/<modelo>/fg/<pj>/<pj>-vNN.png        sprites RGBA
  guion/bgm/*.mp3                                           música BGM

Salidas
  game/images/renders/<conjunto>/<escena>/<escena>.jpg      escenas comprimidas
  game/images/renders/<conjunto>/fg/<pj>/<pj>.png           sprites PNG + alfa
  game/audio/bgm/<nombre>.ogg                               BGM en Ogg Vorbis

Conjuntos que prepara (el jugador los cambia en Preferencias):
  qwen-v1  qwen   variante -v01   (por defecto)
  qwen-v2  qwen   variante -v02
  qwen-v3  qwen   variante -v03
  minimax  minimax    variante -v01   (aún sin renders)
  nanobanana nanobanana variante -v01 (aún sin renders)

Si una variante concreta no existe para un asset se usa la mejor disponible
(-vNN más próxima, o el nombre sin sufijo), para que ningún conjunto quede
incompleto.

Parámetros (env o flags; ver --help):
  IMG_SIZE=720       lado máximo (cuadrado) de escenas y sprites
  JPG_QUALITY=82     calidad JPEG de las escenas (1-100)
  PNG_QUALITY=70-90  rango de calidad para pngquant en los sprites
  OGG_QUALITY=5      calidad Vorbis (-q:a) de la música, 0-10

Uso:
  python3 tools/prepare_assets.py [--root DIR] [--sets a,b] [--clean] [...]
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

# nombre_conjunto -> (carpeta en guion/render/renders/, variante preferida)
SETS = {
    "qwen-v1": ("qwen", "v01"),
    "qwen-v2": ("qwen", "v02"),
    "qwen-v3": ("qwen", "v03"),
    "minimax": ("minimax", "v01"),
    "nanobanana": ("nanobanana", "v01"),
}

# Alias de carpeta fuente admitidos por modelo (batch_render.py usa el primero).
SOURCE_DIR_ALIASES = {
    "qwen": ("qwen",),
    "minimax": ("minimax",),
    "nanobanana": ("nanobanana", "nano-banana", "nano_banana"),
}

IMG_EXTS = ("png", "jpg", "jpeg", "webp")
AUDIO_EXTS = ("mp3", "wav", "flac", "m4a", "aac", "ogg", "opus")

DEFAULT_SIZE = 720
DEFAULT_JPG_QUALITY = 82
DEFAULT_PNG_QUALITY = "70-90"
DEFAULT_OGG_QUALITY = 5


def log(msg: str) -> None:
    print(f"==> {msg}", flush=True)


## ImageMagick 7 expone 'magick'; Debian bookworm (IM6) sólo 'convert'.
MAGICK = shutil.which("magick") or shutil.which("convert") or "magick"


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)


def temp_name(dst: Path, ext: str) -> Path:
    """Temporal único por proceso/hilo: dos builds en paralelo no deben pisarse
    (p. ej. ./build.sh --target windows y --target linux a la vez)."""
    uniq = f"{os.getpid()}-{threading.get_ident():x}"
    return dst.with_name(f"{dst.stem}.{uniq}{ext}")


def human(n: int) -> str:
    for unit in ("B", "KiB", "MiB", "GiB"):
        if n < 1024 or unit == "GiB":
            return f"{n:.1f} {unit}" if unit != "B" else f"{n} B"
        n /= 1024
    return f"{n} B"


def env_int(name: str, default: int) -> int:
    """Valor entero de la variable de entorno `name` (vacío o ausente = default)."""
    raw = os.environ.get(name, "").strip()
    try:
        return int(raw) if raw else default
    except ValueError:
        return default


def find_source_dir(renders_root: Path, model: str) -> Path | None:
    for alias in SOURCE_DIR_ALIASES.get(model, (model,)):
        cand = renders_root / alias
        if cand.is_dir():
            return cand
    return None


def pick_variant(asset_dir: Path, asset_id: str, variant: str) -> Path | None:
    """Elige el render de `asset_id` en `asset_dir` para la variante pedida.

    Prioridad: variante exacta -> nombre sin sufijo -> resto de variantes
    (la más próxima a la pedida primero).
    """
    def candidates(suffix: str) -> list[Path]:
        return [asset_dir / f"{asset_id}{suffix}.{ext}" for ext in IMG_EXTS]

    for path in candidates(f"-{variant}"):
        if path.is_file():
            return path
    for path in candidates(""):
        if path.is_file():
            return path

    wanted = variant.lstrip("v")
    try:
        wanted_n = int(wanted)
    except ValueError:
        wanted_n = 1

    found: list[tuple[int, Path]] = []
    for path in asset_dir.glob(f"{asset_id}-v*.*"):
        if path.suffix.lower().lstrip(".") not in IMG_EXTS:
            continue
        stem = path.stem.rsplit("-v", 1)
        if len(stem) != 2 or not stem[1].isdigit():
            continue
        found.append((abs(int(stem[1]) - wanted_n), path))
    if found:
        found.sort(key=lambda item: (item[0], item[1].name))
        return found[0][1]
    return None


def up_to_date(src: Path, dst: Path) -> bool:
    return dst.is_file() and dst.stat().st_mtime >= src.stat().st_mtime


def compress_scene(src: Path, dst: Path, size: int, quality: int) -> int:
    dst.parent.mkdir(parents=True, exist_ok=True)
    ## El temporal debe conservar la extensión final: ImageMagick y ffmpeg
    ## deducen el formato por ella.
    tmp = temp_name(dst, ".tmp.jpg")
    res = run([
        MAGICK, str(src),
        "-resize", f"{size}x{size}>",
        "-strip", "-interlace", "Plane",
        "-quality", str(quality),
        str(tmp),
    ])
    if res.returncode != 0:
        raise RuntimeError(res.stderr.decode().strip() or "magick falló")
    tmp.replace(dst)
    return dst.stat().st_size


def compress_fg(src: Path, dst: Path, size: int, png_quality: str) -> int:
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp = temp_name(dst, ".tmp.png")
    res = run([
        MAGICK, str(src),
        "-resize", f"{size}x{size}>",
        "-strip", f"PNG32:{tmp}",
    ])
    if res.returncode != 0:
        raise RuntimeError(res.stderr.decode().strip() or "magick falló")

    quant = run([
        "pngquant",
        "--quality", png_quality,
        "--speed", "1",
        "--force", "--strip",
        "--output", str(dst),
        str(tmp),
    ])
    if quant.returncode != 0:
        # pngquant devuelve 99 si no alcanza el rango de calidad: el PNG
        # redimensionado (sin paleta) sigue siendo válido y comprimible.
        shutil.copyfile(tmp, dst)
    tmp.unlink(missing_ok=True)

    opt = run(["optipng", "-o2", "-quiet", str(dst)])
    if opt.returncode != 0:
        print(f"aviso: optipng no pudo optimizar {dst.name}", file=sys.stderr)
    return dst.stat().st_size


def convert_audio(src: Path, dst: Path, quality: int) -> int:
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp = temp_name(dst, ".tmp.ogg")
    res = run([
        "ffmpeg", "-y", "-v", "error",
        "-i", str(src),
        "-vn",
        "-c:a", "libvorbis", "-q:a", str(quality),
        str(tmp),
    ])
    if res.returncode != 0:
        raise RuntimeError(res.stderr.decode().strip() or "ffmpeg falló")
    tmp.replace(dst)
    return dst.stat().st_size


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Comprime renders y BGM de guion/ al árbol game/ (imágenes "
                    "en JPG/PNG optimizado y audio en Ogg Vorbis).")
    ap.add_argument("--root", default=".", help="raíz del repositorio (default: .)")
    ap.add_argument("--sets", default="all",
                    help="conjuntos a preparar, separados por comas "
                         "(qwen-v1,qwen-v2,qwen-v3,minimax,nanobanana) o 'all'")
    ap.add_argument("--clean", action="store_true",
                    help="regenera todo aunque los destinos estén al día")
    ap.add_argument("--size", type=int,
                    default=env_int("IMG_SIZE", DEFAULT_SIZE),
                    help=f"lado máximo en píxeles de escenas y sprites "
                         f"(default: {DEFAULT_SIZE}, env IMG_SIZE)")
    ap.add_argument("--jpg-quality", type=int,
                    default=env_int("JPG_QUALITY", DEFAULT_JPG_QUALITY),
                    help=f"calidad JPEG de las escenas 1-100 "
                         f"(default: {DEFAULT_JPG_QUALITY}, env JPG_QUALITY)")
    ap.add_argument("--png-quality",
                    default=os.environ.get("PNG_QUALITY", "").strip() or DEFAULT_PNG_QUALITY,
                    help=f"rango de calidad pngquant 'min-max' para los sprites "
                         f"(default: {DEFAULT_PNG_QUALITY}, env PNG_QUALITY)")
    ap.add_argument("--ogg-quality", type=int,
                    default=env_int("OGG_QUALITY", DEFAULT_OGG_QUALITY),
                    help=f"calidad Vorbis -q:a 0-10 de la música "
                         f"(default: {DEFAULT_OGG_QUALITY}, env OGG_QUALITY)")
    ap.add_argument("--jobs", type=int,
                    default=env_int("ASSETS_JOBS", os.cpu_count() or 2),
                    help="procesos en paralelo (default: núcleos de la CPU, "
                         "env ASSETS_JOBS)")
    args = ap.parse_args()

    root = Path(args.root).resolve()
    renders_root = root / "guion" / "render" / "renders"
    bgm_root = root / "guion" / "bgm"
    game_root = root / "game"

    if args.sets.strip().lower() == "all":
        wanted = list(SETS)
    else:
        wanted = [s.strip() for s in args.sets.split(",") if s.strip()]
        unknown = [s for s in wanted if s not in SETS]
        if unknown:
            ap.error(f"conjuntos desconocidos: {unknown} (válidos: {list(SETS)})")

    for tool in ("pngquant", "optipng", "ffmpeg"):
        if shutil.which(tool) is None:
            ap.error(f"falta la herramienta '{tool}' (usa la imagen Docker de build.sh)")
    if shutil.which("magick") is None and shutil.which("convert") is None:
        ap.error("falta ImageMagick ('magick' o 'convert'; usa la imagen Docker de build.sh)")

    tasks: list[tuple[str, Path, Path]] = []   # (tipo, src, dst)
    missing_sets: list[str] = []

    for set_name in wanted:
        model, variant = SETS[set_name]
        src_dir = find_source_dir(renders_root, model)
        if src_dir is None:
            missing_sets.append(set_name)
            continue

        # Escenas: subdirectorios de primer nivel (excepto fg/ y _*).
        for asset_dir in sorted(p for p in src_dir.iterdir()
                                if p.is_dir() and p.name != "fg"
                                and not p.name.startswith("_")):
            src = pick_variant(asset_dir, asset_dir.name, variant)
            if src is None:
                print(f"aviso: sin render para {asset_dir.name} ({set_name})",
                      file=sys.stderr)
                continue
            dst = (game_root / "images" / "renders" / set_name
                   / asset_dir.name / f"{asset_dir.name}.jpg")
            tasks.append(("scene", src, dst))

        # Personajes foreground (PNG con alfa).
        fg_root = src_dir / "fg"
        if fg_root.is_dir():
            for char_dir in sorted(p for p in fg_root.iterdir() if p.is_dir()):
                src = pick_variant(char_dir, char_dir.name, variant)
                if src is None:
                    print(f"aviso: sin sprite para {char_dir.name} ({set_name})",
                          file=sys.stderr)
                    continue
                dst = (game_root / "images" / "renders" / set_name
                       / "fg" / char_dir.name / f"{char_dir.name}.png")
                tasks.append(("fg", src, dst))

    # BGM: un único Ogg compartido por todos los conjuntos.
    if bgm_root.is_dir():
        for src in sorted(bgm_root.iterdir()):
            if not src.is_file() or src.suffix.lower().lstrip(".") not in AUDIO_EXTS:
                continue
            dst = game_root / "audio" / "bgm" / f"{src.stem}.ogg"
            tasks.append(("audio", src, dst))

    if args.clean:
        shutil.rmtree(game_root / "images" / "renders", ignore_errors=True)
        for _, _, dst in tasks:
            dst.unlink(missing_ok=True)

    pending = [t for t in tasks
               if args.clean or not up_to_date(t[1], t[2])]
    log(f"Assets: {len(tasks)} total, {len(pending)} por procesar "
        f"(conjuntos: {', '.join(wanted)})")

    stats = {"scene": [0, 0, 0], "fg": [0, 0, 0], "audio": [0, 0, 0]}
    errors: list[str] = []

    def work(task: tuple[str, Path, Path]) -> tuple[str, int, int, str | None]:
        kind, src, dst = task
        try:
            before = src.stat().st_size
            if kind == "scene":
                after = compress_scene(src, dst, args.size, args.jpg_quality)
            elif kind == "fg":
                after = compress_fg(src, dst, args.size, args.png_quality)
            else:
                after = convert_audio(src, dst, args.ogg_quality)
            return kind, before, after, None
        except Exception as exc:  # noqa: BLE001
            return kind, 0, 0, f"{src}: {exc}"

    with ThreadPoolExecutor(max_workers=max(1, args.jobs)) as pool:
        for (kind, src, dst), result in zip(pending, pool.map(work, pending)):
            k, before, after, err = result
            if err:
                errors.append(err)
                continue
            stats[k][0] += 1
            stats[k][1] += before
            stats[k][2] += after

    labels = {"scene": "Escenas (JPG)", "fg": "Sprites FG (PNG)",
              "audio": "Música BGM (OGG)"}
    print()
    for kind, label in labels.items():
        count, before, after = stats[kind]
        saved = 100.0 * (1 - after / before) if before else 0.0
        print(f"{label:20} {count:4} archivos   "
              f"{human(before):>10} -> {human(after):>10}  (-{saved:.0f}%)")
    if missing_sets:
        print(f"\nConjuntos sin renders aún (opciones no disponibles): "
              f"{', '.join(missing_sets)}")
    if errors:
        print(f"\n{len(errors)} errores:", file=sys.stderr)
        for err in errors:
            print(f"  {err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
