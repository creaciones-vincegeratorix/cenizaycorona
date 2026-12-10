#!/usr/bin/env python3
"""prepare_assets.py — Comprime renders, menú, BGM (Opus) y videos (WebM) a `game/`.

Lo ejecuta `build.sh` dentro de la imagen Docker `renpy-assets` (ffmpeg,
ImageMagick, pngquant, optipng). Los resultados NUNCA se suben a git: se
regeneran en cada compilación desde las fuentes de `guion/`.

Entradas
  guion/render/renders/<modelo>/<escena>/<escena>-vNN.png   escenas (layout por carpeta)
  guion/render/renders/<modelo>/<arco>/<escena>.jpeg        escenas (layout por arco, p. ej. nanobanana)
  guion/render/renders/<modelo>/fg/<pj>/<pj>(-vNN).png      sprites RGBA
  guion/render/renders/00-menu-principal.jpeg               fondo del menú principal
  guion/bgm/*.mp3                                           música BGM (48 pistas)
  guion/videos/*.mp4                                        videos (intro, promo y finales)

Salidas
  game/images/renders/<conjunto>/<escena>/<escena>.jpg      escenas 720p (JPEG 85%)
  game/images/renders/<conjunto>/fg/<pj>/<pj>.png           sprites 720p (PNG + alfa)
  game/images/gui/main_menu_bg.jpg                          fondo del menú 1280x720 (JPEG 85%)
  game/audio/bgm/<nombre>.opus                              BGM en Opus
  game/videos/<nombre>.webm                                 videos 720p (VP9 + Opus)

Conjuntos que prepara (orden de prioridad por defecto):
  nanobanana   nanobanana   variante -v01   (por defecto)
  minimax      minimax      variante -v01   (respaldo 1)
  qwen-v1      qwen         variante -v01   (respaldo 2)
  qwen-v2      qwen         variante -v02   (respaldo 3)
  qwen-v3      qwen         variante -v03   (respaldo 4)

Parámetros (env o flags; ver --help):
  IMG_SIZE=720         altura máxima 720p (1280x720 escenas, 720x720 sprites FG)
  JPG_QUALITY=85       calidad JPEG de las escenas y menú (1-100)
  PNG_QUALITY=70-85    rango de calidad pngquant en los sprites FG
  OPUS_BITRATE=96k     bitrate Opus de la música BGM
  VIDEO_CRF=32         calidad VP9 CRF de los videos (menor = más calidad)

Uso:
  python3 tools/prepare_assets.py [--root DIR] [--sets a,b] [--clean] [...]
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import threading
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path

# nombre_conjunto -> (carpeta en guion/render/renders/, variante preferida)
SETS = {
    "nanobanana": ("nanobanana", "v01"),
    "minimax": ("minimax", "v01"),
    "qwen-v1": ("qwen", "v01"),
    "qwen-v2": ("qwen", "v02"),
    "qwen-v3": ("qwen", "v03"),
}

# Alias de carpeta fuente admitidos por modelo (batch_render.py usa el primero).
SOURCE_DIR_ALIASES = {
    "nanobanana": ("nanobanana", "nano-banana", "nano_banana"),
    "minimax": ("minimax",),
    "qwen": ("qwen",),
}

IMG_EXTS = ("png", "jpg", "jpeg", "webp")
AUDIO_EXTS = ("mp3", "wav", "flac", "m4a", "aac", "ogg", "opus")
VIDEO_EXTS = ("mp4", "webm", "mkv", "mov")

DEFAULT_SIZE = 720
DEFAULT_JPG_QUALITY = 85
DEFAULT_PNG_QUALITY = "70-85"
DEFAULT_OPUS_BITRATE = "96k"
DEFAULT_VIDEO_CRF = 32
DEFAULT_REMBG_MODEL = "isnet-general-use"

RE_VARIANT_STEM = re.compile(r"^(.*?)(?:-v(\d+))?$")

_REMBG_LOCK = threading.Lock()
_REMBG_SEM = threading.Semaphore(2)
_REMBG_SESSIONS: dict[str, object] = {}

FG_GIF_CLEANER_VERSION = "chromakey-vfx-aggressive-v1"


def _frame_has_green_chroma(rgba) -> bool:
    """Detecta si el perímetro del frame corresponde a un fondo croma verde (#00FF00)."""
    w, h = rgba.size
    if w == 0 or h == 0:
        return False
    data = rgba.tobytes()
    green_votes = 0
    total_votes = 0

    def _check(idx: int) -> None:
        nonlocal green_votes, total_votes
        off = idx * 4
        r, g, b, a = data[off], data[off + 1], data[off + 2], data[off + 3]
        if a < 16:
            return
        total_votes += 1
        mx = r if r > b else b
        if g >= 75 and (g - mx) >= 22:
            green_votes += 1

    for x in range(0, w, max(1, w // 90)):
        _check(x)
        if h > 1:
            _check((h - 1) * w + x)
    for y in range(1, h - 1, max(1, h // 90)):
        _check(y * w)
        if w > 1:
            _check(y * w + (w - 1))

    return total_votes > 0 and (green_votes / total_votes) >= 0.35


def _clean_fg_gif_chroma_worker(job: tuple[str, str, int, int, str]) -> tuple[int, int, str]:
    """Limpia un GIF FG con fondo chroma #00FF00 usando transparencia VFX agresiva."""
    src_str, dst_str, size, webp_quality, transparency_dir = job
    try:
        if transparency_dir not in sys.path:
            sys.path.insert(0, transparency_dir)
        import transparency as T
        from PIL import Image

        src = Path(src_str)
        dst = Path(dst_str)
        dst.parent.mkdir(parents=True, exist_ok=True)
        char_name = dst.parent.name
        (dst.parent / f"{char_name}.png").unlink(missing_ok=True)

        frames_out: list[str] = []
        durations: list[float] = []
        total_bytes = 0

        with Image.open(src) as im:
            n_frames = getattr(im, "n_frames", 1)
            for idx in range(n_frames):
                im.seek(idx)
                dur_ms = im.info.get("duration", 100) or 100
                durations.append(round(max(0.02, dur_ms / 1000.0), 4))
                rgba = im.convert("RGBA")

                cutout, _ = T.remove_background_chromakey_vfx(
                    rgba,
                    aggressive=True,
                    force_green=True,
                )

                if cutout.width > size or cutout.height > size:
                    cutout.thumbnail((size, size), Image.Resampling.LANCZOS)

                fname = f"frame_{idx:02d}.webp"
                fdst = dst.parent / fname
                ftmp = temp_name(fdst, ".tmp.webp")
                cutout.save(ftmp, format="WEBP", quality=webp_quality, method=6)
                ftmp.replace(fdst)
                total_bytes += fdst.stat().st_size
                frames_out.append(fname)

        for old_frame in dst.parent.glob("frame_*.webp"):
            if old_frame.name not in frames_out:
                old_frame.unlink(missing_ok=True)

        meta = {"count": len(frames_out), "durations": durations, "frames": frames_out}
        mtmp = temp_name(dst, ".tmp.json")
        mtmp.write_text(json.dumps(meta, separators=(",", ":")), encoding="utf-8")
        mtmp.replace(dst)
        return src.stat().st_size, total_bytes + dst.stat().st_size, ""
    except Exception as exc:  # noqa: BLE001
        return 0, 0, str(exc)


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


def normalize_asset_id(raw_stem: str) -> tuple[str, int | None]:
    """Devuelve (asset_id, numero_variante_o_None) limpiando prefijos 'ID: '."""
    cleaned = raw_stem.strip()
    if cleaned.startswith("ID:"):
        cleaned = cleaned[3:].strip()
    m = RE_VARIANT_STEM.match(cleaned)
    if m and m.group(2) is not None:
        return m.group(1), int(m.group(2))
    return cleaned, None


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


def discover_scene_renders(src_dir: Path, variant: str) -> list[tuple[str, Path]]:
    """Descubre todas las escenas bajo `src_dir`, admitiendo dos estructuras:

    1. Subcarpeta por escena: `<model>/<scene_id>/<scene_id>(-vNN).<ext>` (qwen)
    2. Agrupada por arco o plana: `<model>/<arco>/<scene_id>.<ext>` (nanobanana)
    """
    try:
        wanted_n = int(variant.lstrip("v"))
    except ValueError:
        wanted_n = 1

    by_id: dict[str, list[tuple[int, int, Path]]] = {}

    def register(asset_id: str, path: Path, var_n: int | None) -> None:
        if var_n == wanted_n:
            prio = (0, 0)
        elif var_n is None:
            prio = (1, 0)
        else:
            prio = (2, abs(var_n - wanted_n))
        by_id.setdefault(asset_id, []).append((prio[0], prio[1], path))

    # Archivos directos bajo src_dir (layout plano)
    for p in sorted(src_dir.iterdir()):
        if p.is_file() and p.suffix.lower().lstrip(".") in IMG_EXTS and not p.name.startswith("_"):
            aid, vn = normalize_asset_id(p.stem)
            if aid:
                register(aid, p, vn)

    # Subdirectorios (excepto fg/ y _*)
    for sub in sorted(p for p in src_dir.iterdir()
                      if p.is_dir() and p.name != "fg" and not p.name.startswith("_")):
        direct = pick_variant(sub, sub.name, variant)
        if direct is not None:
            _, vn = normalize_asset_id(direct.stem)
            register(sub.name, direct, vn)
            continue

        # Si la subcarpeta agrupa varias escenas (p. ej. 0-introduccion/)
        for img in sorted(sub.iterdir()):
            if img.is_file() and img.suffix.lower().lstrip(".") in IMG_EXTS and not img.name.startswith("_"):
                aid, vn = normalize_asset_id(img.stem)
                if aid:
                    register(aid, img, vn)

    selected: list[tuple[str, Path]] = []
    for asset_id in sorted(by_id):
        cands = sorted(by_id[asset_id], key=lambda item: (item[0], item[1], item[2].name))
        selected.append((asset_id, cands[0][2]))
    return selected


def up_to_date(src: Path, dst: Path) -> bool:
    return dst.is_file() and dst.stat().st_mtime >= src.stat().st_mtime


def up_to_date_task(kind: str, src: Path, dst: Path) -> bool:
    if not up_to_date(src, dst):
        return False
    if kind == "fg_gif":
        try:
            meta = json.loads(dst.read_text(encoding="utf-8"))
            frames = meta.get("frames") or []
            if not frames:
                return False
            return all((dst.parent / fname).is_file() for fname in frames)
        except Exception:  # noqa: BLE001
            return False
    return True


def _get_rembg_session(model_name: str):
    with _REMBG_LOCK:
        sess = _REMBG_SESSIONS.get(model_name)
        if sess is None:
            from rembg import new_session
            sess = new_session(model_name)
            _REMBG_SESSIONS[model_name] = sess
        return sess


def compress_fg_gif(
    src: Path,
    dst: Path,
    size: int,
    webp_quality: int,
    rembg_model: str,
) -> int:
    """Extrae frames de un GIF FG, quita fondo con rembg y guarda WebP RGBA + anim.json."""
    from PIL import Image
    from rembg import remove

    dst.parent.mkdir(parents=True, exist_ok=True)
    # Limpiar posible PNG estático previo del mismo personaje.
    char_name = dst.parent.name
    (dst.parent / f"{char_name}.png").unlink(missing_ok=True)

    sess = _get_rembg_session(rembg_model)
    frames_out: list[str] = []
    durations: list[float] = []
    total_bytes = 0

    with Image.open(src) as im:
        n_frames = getattr(im, "n_frames", 1)
        for idx in range(n_frames):
            im.seek(idx)
            dur_ms = im.info.get("duration", 100) or 100
            durations.append(round(max(0.02, dur_ms / 1000.0), 4))
            rgba = im.convert("RGBA")

            with _REMBG_SEM:
                cutout = remove(rgba, session=sess)

            if cutout.width > size or cutout.height > size:
                cutout.thumbnail((size, size), Image.Resampling.LANCZOS)

            fname = f"frame_{idx:02d}.webp"
            fdst = dst.parent / fname
            ftmp = temp_name(fdst, ".tmp.webp")
            cutout.save(ftmp, format="WEBP", quality=webp_quality, method=6)
            ftmp.replace(fdst)
            total_bytes += fdst.stat().st_size
            frames_out.append(fname)

    # Eliminar frames sobrantes si antes había más frames.
    for old_frame in dst.parent.glob("frame_*.webp"):
        if old_frame.name not in frames_out:
            old_frame.unlink(missing_ok=True)

    meta = {"count": len(frames_out), "durations": durations, "frames": frames_out}
    mtmp = temp_name(dst, ".tmp.json")
    mtmp.write_text(json.dumps(meta, separators=(",", ":")), encoding="utf-8")
    mtmp.replace(dst)
    return total_bytes + dst.stat().st_size


def compress_scene(src: Path, dst: Path, size: int, quality: int) -> int:
    """Comprime escena a 720p (1280x720> para panorámicas, 720x720> cuadradas)."""
    dst.parent.mkdir(parents=True, exist_ok=True)
    max_w = round(size * 16 / 9)
    max_h = size
    tmp = temp_name(dst, ".tmp.jpg")
    res = run([
        MAGICK, str(src),
        "-resize", f"{max_w}x{max_h}>",
        "-strip", "-interlace", "Plane",
        "-quality", str(quality),
        str(tmp),
    ])
    if res.returncode != 0:
        raise RuntimeError(res.stderr.decode().strip() or "magick falló")
    tmp.replace(dst)
    return dst.stat().st_size


def compress_menu(src: Path, dst: Path, size: int, quality: int) -> int:
    """Comprime la imagen del menú principal a 16:9 exacto (1280x720) en JPEG."""
    dst.parent.mkdir(parents=True, exist_ok=True)
    max_w = round(size * 16 / 9)
    max_h = size
    tmp = temp_name(dst, ".tmp.jpg")
    res = run([
        MAGICK, str(src),
        "-resize", f"{max_w}x{max_h}^",
        "-gravity", "center",
        "-extent", f"{max_w}x{max_h}",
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


def convert_audio(src: Path, dst: Path, bitrate: str) -> int:
    """Convierte BGM a Opus (.opus) con VBR optimizado para música."""
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp = temp_name(dst, ".tmp.opus")
    res = run([
        "ffmpeg", "-y", "-v", "error",
        "-i", str(src),
        "-vn",
        "-c:a", "libopus",
        "-b:a", bitrate,
        "-vbr", "on",
        "-application", "audio",
        str(tmp),
    ])
    if res.returncode != 0:
        raise RuntimeError(res.stderr.decode().strip() or "ffmpeg opus falló")
    tmp.replace(dst)
    return dst.stat().st_size


def convert_video(src: Path, dst: Path, size: int, crf: int, audio_bitrate: str) -> int:
    """Transcodifica video a WebM 720p (VP9 + Opus), compatible con Ren'Py en Desktop y Android."""
    dst.parent.mkdir(parents=True, exist_ok=True)
    max_w = round(size * 16 / 9)
    max_h = size
    tmp = temp_name(dst, ".tmp.webm")
    vf = (
        f"scale=w='min({max_w},iw)':h='min({max_h},ih)':"
        f"force_original_aspect_ratio=decrease,"
        f"scale=trunc(iw/2)*2:trunc(ih/2)*2"
    )
    res = run([
        "ffmpeg", "-y", "-v", "error",
        "-i", str(src),
        "-vf", vf,
        "-c:v", "libvpx-vp9",
        "-crf", str(crf),
        "-b:v", "0",
        "-row-mt", "1",
        "-deadline", "good",
        "-cpu-used", "2",
        "-pix_fmt", "yuv420p",
        "-c:a", "libopus",
        "-b:a", audio_bitrate,
        str(tmp),
    ])
    if res.returncode != 0:
        raise RuntimeError(res.stderr.decode().strip() or "ffmpeg webm falló")
    tmp.replace(dst)
    return dst.stat().st_size


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Comprime renders, menú, BGM (Opus) y videos (WebM) de guion/ a game/.")
    ap.add_argument("--root", default=".", help="raíz del repositorio (default: .)")
    ap.add_argument("--sets", default="all",
                    help="conjuntos a preparar, separados por comas "
                         "(nanobanana,minimax,qwen-v1,qwen-v2,qwen-v3) o 'all'")
    ap.add_argument("--clean", action="store_true",
                    help="regenera todo aunque los destinos estén al día")
    ap.add_argument("--size", type=int,
                    default=env_int("IMG_SIZE", DEFAULT_SIZE),
                    help=f"altura máxima 720p en píxeles (1280x720 escenas, 720x720 FG; "
                         f"default: {DEFAULT_SIZE}, env IMG_SIZE)")
    ap.add_argument("--jpg-quality", type=int,
                    default=env_int("JPG_QUALITY", DEFAULT_JPG_QUALITY),
                    help=f"calidad JPEG de escenas y menú 1-100 "
                         f"(default: {DEFAULT_JPG_QUALITY}, env JPG_QUALITY)")
    ap.add_argument("--png-quality",
                    default=os.environ.get("PNG_QUALITY", "").strip() or DEFAULT_PNG_QUALITY,
                    help=f"rango de calidad pngquant 'min-max' para los sprites FG "
                         f"(default: {DEFAULT_PNG_QUALITY}, env PNG_QUALITY)")
    ap.add_argument("--opus-bitrate",
                    default=os.environ.get("OPUS_BITRATE", "").strip() or DEFAULT_OPUS_BITRATE,
                    help=f"bitrate Opus para BGM y audio de video "
                         f"(default: {DEFAULT_OPUS_BITRATE}, env OPUS_BITRATE)")
    ap.add_argument("--video-crf", type=int,
                    default=env_int("VIDEO_CRF", DEFAULT_VIDEO_CRF),
                    help=f"CRF VP9 para videos WebM "
                         f"(default: {DEFAULT_VIDEO_CRF}, env VIDEO_CRF)")
    ap.add_argument("--rembg-model",
                    default=os.environ.get("REMBG_MODEL", "").strip() or DEFAULT_REMBG_MODEL,
                    help=f"modelo rembg para quitar fondo de GIFs FG "
                         f"(default: {DEFAULT_REMBG_MODEL}, env REMBG_MODEL)")
    ap.add_argument("--jobs", type=int,
                    default=env_int("ASSETS_JOBS", os.cpu_count() or 2),
                    help="procesos en paralelo (default: núcleos de la CPU, "
                         "env ASSETS_JOBS)")
    args = ap.parse_args()

    root = Path(args.root).resolve()
    renders_root = root / "guion" / "render" / "renders"
    bgm_root = root / "guion" / "bgm"
    videos_root = root / "guion" / "videos"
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

        # Escenas (soporta carpetas por escena y carpetas por arco).
        for asset_id, src in discover_scene_renders(src_dir, variant):
            dst = (game_root / "images" / "renders" / set_name
                   / asset_id / f"{asset_id}.jpg")
            tasks.append(("scene", src, dst))

        # Personajes foreground (PNG con alfa en fg/<pj>/ o GIF animado en 00-personajes-fg/).
        seen_fgs: set[str] = set()
        fg_root = src_dir / "fg"
        if fg_root.is_dir():
            for char_dir in sorted(p for p in fg_root.iterdir() if p.is_dir()):
                src = pick_variant(char_dir, char_dir.name, variant)
                if src is None:
                    print(f"aviso: sin sprite para {char_dir.name} ({set_name})",
                          file=sys.stderr)
                    continue
                seen_fgs.add(char_dir.name)
                dst = (game_root / "images" / "renders" / set_name
                       / "fg" / char_dir.name / f"{char_dir.name}.png")
                tasks.append(("fg", src, dst))

        fg_gif_root = src_dir / "00-personajes-fg"
        if fg_gif_root.is_dir():
            for src in sorted(fg_gif_root.iterdir()):
                if not src.is_file() or src.name.startswith("_"):
                    continue
                ext = src.suffix.lower().lstrip(".")
                if ext != "gif" and ext not in IMG_EXTS:
                    continue
                char_key = src.stem
                if char_key.startswith("fg-"):
                    char_key = char_key[3:]
                if not char_key or char_key in seen_fgs:
                    continue
                seen_fgs.add(char_key)
                if ext == "gif":
                    dst = (game_root / "images" / "renders" / set_name
                           / "fg" / char_key / "anim.json")
                    tasks.append(("fg_gif", src, dst))
                else:
                    dst = (game_root / "images" / "renders" / set_name
                           / "fg" / char_key / f"{char_key}.png")
                    tasks.append(("fg", src, dst))

    # Imagen del menú principal (1280x720 JPEG 85%).
    for ext in IMG_EXTS:
        menu_src = renders_root / f"00-menu-principal.{ext}"
        if menu_src.is_file():
            menu_dst = game_root / "images" / "gui" / "main_menu_bg.jpg"
            tasks.append(("menu", menu_src, menu_dst))
            break

    # BGM: todas las pistas en Opus (.opus). Limpia posibles .ogg obsoletos.
    bgm_out_dir = game_root / "audio" / "bgm"
    if bgm_out_dir.is_dir():
        for stale_ogg in bgm_out_dir.glob("*.ogg"):
            stale_ogg.unlink(missing_ok=True)
    if bgm_root.is_dir():
        for src in sorted(bgm_root.iterdir()):
            if not src.is_file() or src.suffix.lower().lstrip(".") not in AUDIO_EXTS:
                continue
            dst = bgm_out_dir / f"{src.stem}.opus"
            tasks.append(("audio", src, dst))

    # Videos: intro, promo 16:9 y finales canónicos (WebM VP9 + Opus).
    if videos_root.is_dir():
        for src in sorted(videos_root.iterdir()):
            if not src.is_file() or src.suffix.lower().lstrip(".") not in VIDEO_EXTS:
                continue
            dst = game_root / "videos" / f"{src.stem}.webm"
            tasks.append(("video", src, dst))

    params_file = game_root / "images" / "renders" / ".assets_params.json"
    cur_params = {
        "size": args.size,
        "jpg_quality": args.jpg_quality,
        "png_quality": args.png_quality,
        "rembg_model": args.rembg_model,
        "fg_gif_cleaner": FG_GIF_CLEANER_VERSION,
    }
    prev_params: dict[str, object] = {}
    if params_file.is_file():
        try:
            prev_params = json.loads(params_file.read_text(encoding="utf-8"))
        except Exception:  # noqa: BLE001
            prev_params = {}

    if args.clean:
        shutil.rmtree(game_root / "images" / "renders", ignore_errors=True)
        shutil.rmtree(game_root / "videos", ignore_errors=True)
        (game_root / "images" / "gui" / "main_menu_bg.jpg").unlink(missing_ok=True)
        for _, _, dst in tasks:
            dst.unlink(missing_ok=True)
        prev_params = {}

    def needs_work(kind: str, src: Path, dst: Path) -> bool:
        if args.clean or not up_to_date_task(kind, src, dst):
            return True
        if kind in ("scene", "menu") and (
            prev_params.get("size") != args.size
            or prev_params.get("jpg_quality") != args.jpg_quality
        ):
            return True
        if kind == "fg" and (
            prev_params.get("size") != args.size
            or prev_params.get("png_quality") != args.png_quality
        ):
            return True
        if kind == "fg_gif" and (
            prev_params.get("jpg_quality") != args.jpg_quality
            or prev_params.get("rembg_model") != args.rembg_model
            or prev_params.get("fg_gif_cleaner") != FG_GIF_CLEANER_VERSION
            or (
                prev_params.get("size") != args.size
                and min(int(prev_params.get("size") or 0), args.size) < 640
            )
        ):
            return True
        return False

    pending = [t for t in tasks if needs_work(*t)]
    log(f"Assets: {len(tasks)} total, {len(pending)} por procesar "
        f"(conjuntos: {', '.join(wanted)})")

    stats = {
        "scene": [0, 0, 0],
        "fg": [0, 0, 0],
        "fg_gif": [0, 0, 0],
        "menu": [0, 0, 0],
        "audio": [0, 0, 0],
        "video": [0, 0, 0],
    }
    errors: list[str] = []

    def work(task: tuple[str, Path, Path]) -> tuple[str, int, int, str | None]:
        kind, src, dst = task
        try:
            before = src.stat().st_size
            if kind == "scene":
                after = compress_scene(src, dst, args.size, args.jpg_quality)
            elif kind == "menu":
                after = compress_menu(src, dst, args.size, args.jpg_quality)
            elif kind == "fg":
                after = compress_fg(src, dst, args.size, args.png_quality)
            elif kind == "fg_gif":
                after = compress_fg_gif(src, dst, args.size, args.jpg_quality, args.rembg_model)
            elif kind == "audio":
                after = convert_audio(src, dst, args.opus_bitrate)
            else:
                after = convert_video(src, dst, args.size, args.video_crf, args.opus_bitrate)
            return kind, before, after, None
        except Exception as exc:  # noqa: BLE001
            return kind, 0, 0, f"{src}: {exc}"

    # Separar los GIFs FG con fondo chroma verde (#00FF00) para procesarlos en paralelo
    # con ProcessPoolExecutor (CPU-bound puro Python) mediante transparency.py VFX agresivo.
    chroma_gif_tasks: list[tuple[str, Path, Path]] = []
    other_tasks: list[tuple[str, Path, Path]] = []
    transparency_dir = str((root / "guion" / "render").resolve())
    for task in pending:
        kind, src, dst = task
        if kind == "fg_gif":
            try:
                from PIL import Image
                with Image.open(src) as im:
                    im.seek(0)
                    is_green = _frame_has_green_chroma(im.convert("RGBA"))
            except Exception:  # noqa: BLE001
                is_green = False
            if is_green:
                chroma_gif_tasks.append(task)
                continue
        other_tasks.append(task)

    if chroma_gif_tasks:
        log(f"Limpiando {len(chroma_gif_tasks)} GIFs FG con chroma #00FF00 (VFX agresivo)…")
        jobs_args = [
            (str(src), str(dst), args.size, args.jpg_quality, transparency_dir)
            for _, src, dst in chroma_gif_tasks
        ]
        with ProcessPoolExecutor(max_workers=max(1, min(args.jobs, len(jobs_args)))) as pool:
            for (_, src, _), res in zip(chroma_gif_tasks, pool.map(_clean_fg_gif_chroma_worker, jobs_args)):
                before, after, err = res
                if err:
                    errors.append(f"{src}: {err}")
                    continue
                stats["fg_gif"][0] += 1
                stats["fg_gif"][1] += before
                stats["fg_gif"][2] += after

    if other_tasks:
        with ThreadPoolExecutor(max_workers=max(1, args.jobs)) as pool:
            for (kind, src, dst), result in zip(other_tasks, pool.map(work, other_tasks)):
                k, before, after, err = result
                if err:
                    errors.append(err)
                    continue
                stats[k][0] += 1
                stats[k][1] += before
                stats[k][2] += after

    labels = {
        "scene": f"Escenas (JPG {args.size}p)",
        "fg": "Sprites FG (PNG)",
        "fg_gif": "Sprites FG anim (WebP)",
        "menu": "Menú principal (JPG)",
        "audio": "Música BGM (Opus)",
        "video": f"Videos (WebM {args.size}p)",
    }
    print()
    for kind, label in labels.items():
        count, before, after = stats[kind]
        saved = 100.0 * (1 - after / before) if before else 0.0
        print(f"{label:24} {count:4} archivos   "
              f"{human(before):>10} -> {human(after):>10}  (-{saved:.0f}%)")
    if missing_sets:
        print(f"\nConjuntos sin renders aún (opciones no disponibles): "
              f"{', '.join(missing_sets)}")
    if errors:
        print(f"\n{len(errors)} errores:", file=sys.stderr)
        for err in errors:
            print(f"  {err}", file=sys.stderr)
        return 1
    params_file.parent.mkdir(parents=True, exist_ok=True)
    params_file.write_text(json.dumps(cur_params, indent=2), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
