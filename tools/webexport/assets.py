"""assets.py — Conversión de assets del juego a formatos web.

  escenas y menú      JPEG/PNG originales  -> WebP (720p/1080p, calidad 85)
  miniaturas          mismas fuentes       -> WebP 480x270 (galería)
  sprites FG estáticos PNG con alfa        -> WebP con alfa
  sprites FG animados  frames WebP + json  -> un único WebP animado
  música BGM          MP3 original / Opus  -> Opus (Ogg) 96k
  vídeos              WebM preparado       -> copia (o transcodifica el MP4)
  fuentes             NotoSansJP OTF       -> WOFF2 con sólo los glifos usados

Origen de cada imagen: se prefiere el render original de guion/render/renders/
(misma búsqueda que prepare_assets.py, carpetas por escena o por arco y
variantes v01-v03) para evitar recomprimir un JPEG; si no existe, se usa el
archivo ya preparado en game/images/renders/. Sólo se incluyen los conjuntos y
escenas que existen en game/, es decir, los mismos que ofrece el juego.

La caché (por hash de origen + parámetros) hace que las reconstrucciones sean
casi instantáneas y que `--size 720,1080` no reconvierta dos veces lo mismo.
"""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))  # tools/

import prepare_assets as PA  # noqa: E402 - reutiliza su descubrimiento de renders


class AssetsError(Exception):
    pass


def log(msg: str) -> None:
    print(f"==> {msg}", flush=True)


def human(n: float) -> str:
    for unit in ("B", "KiB", "MiB", "GiB"):
        if n < 1024 or unit == "GiB":
            return f"{n:.1f} {unit}" if unit != "B" else f"{n} B"
        n /= 1024
    return f"{n} B"


@dataclass
class Options:
    size: int = 720
    quality: int = 85
    opus_bitrate: str = "96k"
    jobs: int = 0
    legacy_media: bool = False
    clean: bool = False
    thumb_width: int = 480
    sets: list[str] = field(default_factory=list)
    cache_dir: Path | None = None


# --------------------------------------------------------------------------
# Caché de conversiones
# --------------------------------------------------------------------------

class Cache:
    """Caché de conversiones en `<salida>/.cache/<grupo>-<parámetros>/`.

    Los grupos son independientes (imágenes por tamaño/calidad, audio por
    bitrate, vídeo), de modo que `--size 720,1080` no recodifica dos veces la
    música. Las rutas son relativas a la raíz del proyecto, así la misma caché
    sirve en el host y dentro de Docker (donde el repositorio está en /work).
    """

    def __init__(self, root: Path, base: Path, groups: dict[str, str]):
        self.base = base
        self.groups = groups
        self.root = root

    @staticmethod
    def group_of(kind: str) -> str:
        if kind.startswith("audio"):
            return "audio"
        if kind.startswith("video"):
            return "video"
        return "img"

    def key(self, kind: str, sources: list[Path], params: dict) -> str:
        parts = [kind, json.dumps(params, sort_keys=True)]
        for src in sources:
            st = src.stat()
            try:
                name = str(src.relative_to(self.base))
            except ValueError:
                name = str(src)
            parts.append(f"{name}|{st.st_mtime_ns}|{st.st_size}")
        return hashlib.sha1("\n".join(parts).encode("utf-8")).hexdigest()

    def path(self, kind: str, key: str, ext: str) -> Path:
        group = self.group_of(kind)
        p = self.root / f"{group}-{self.groups[group]}" / f"{key}.{ext}"
        p.parent.mkdir(parents=True, exist_ok=True)
        return p

    def link(self, cache_file: Path, dst: Path) -> None:
        dst.parent.mkdir(parents=True, exist_ok=True)
        if dst.exists():
            dst.unlink()
        try:
            os.link(cache_file, dst)
        except OSError:
            shutil.copyfile(cache_file, dst)


# --------------------------------------------------------------------------
# Trabajos (funciones de módulo: se ejecutan en procesos/hilos paralelos)
# --------------------------------------------------------------------------

def _open_rgba(src: str):
    from PIL import Image
    im = Image.open(src)
    im.load()
    if im.mode in ("P", "LA", "L", "1", "I", "I;16", "CMYK"):
        im = im.convert("RGBA") if ("transparency" in im.info or im.mode in ("LA", "P")) \
            else im.convert("RGB")
    return im


def work_scene(job):
    """Escena estática a WebP (contain, sin ampliar)."""
    src, dst, max_w, max_h, quality, menu = job
    from PIL import Image, ImageOps
    im = _open_rgba(src)
    if menu:
        out = ImageOps.fit(im.convert("RGB"), (max_w, max_h),
                           method=Image.Resampling.LANCZOS, centering=(0.5, 0.5))
    else:
        im = im.copy()
        im.thumbnail((max_w, max_h), Image.Resampling.LANCZOS)
        out = im
    Path(dst).parent.mkdir(parents=True, exist_ok=True)
    out.save(dst, format="WEBP", quality=quality, method=6)
    return dst


def work_thumb(job):
    """Miniatura 480x270 sobre negro (las tarjetas de la galería son 16:9)."""
    src, dst, width, height, quality = job
    from PIL import Image, ImageOps
    im = _open_rgba(src).convert("RGB")
    im = ImageOps.contain(im, (width, height), method=Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", (width, height), "#000000")
    canvas.paste(im, ((width - im.width) // 2, (height - im.height) // 2))
    Path(dst).parent.mkdir(parents=True, exist_ok=True)
    canvas.save(dst, format="WEBP", quality=quality, method=5)
    return dst


def work_fg_static(job):
    from PIL import Image
    src, dst, size, quality = job
    im = _open_rgba(src).convert("RGBA")
    im.thumbnail((size, size), Image.Resampling.LANCZOS)
    Path(dst).parent.mkdir(parents=True, exist_ok=True)
    im.save(dst, format="WEBP", quality=quality, method=6, exact=False)
    return dst


def work_fg_anim(job):
    """Empaqueta los frames WebP + anim.json en un único WebP animado."""
    frames, durations, dst, quality = job
    from PIL import Image
    imgs = [Image.open(f).convert("RGBA") for f in frames]
    Path(dst).parent.mkdir(parents=True, exist_ok=True)
    imgs[0].save(dst, format="WEBP", save_all=True, append_images=imgs[1:],
                 duration=[max(20, int(round(d * 1000))) for d in durations],
                 loop=0, quality=quality, method=4)
    for im in imgs:
        im.close()
    return dst


def run_ffmpeg(args: list[str]) -> None:
    res = subprocess.run(["ffmpeg", "-y", "-v", "error", *args],
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if res.returncode != 0:
        raise AssetsError(f"ffmpeg {args[-1]}: {res.stderr.decode(errors='replace')[-400:]}")


def work_audio(job):
    src, dst, bitrate, fmt = job
    Path(dst).parent.mkdir(parents=True, exist_ok=True)
    if fmt == "opus":
        run_ffmpeg(["-i", src, "-vn", "-c:a", "libopus", "-b:a", bitrate,
                    "-vbr", "on", "-application", "audio", dst])
    elif fmt == "aac":
        run_ffmpeg(["-i", src, "-vn", "-c:a", "aac", "-b:a", bitrate, "-movflags", "+faststart", dst])
    else:
        raise AssetsError(f"formato de audio desconocido: {fmt}")
    return dst


def work_video(job):
    src, dst, crf, size = job
    Path(dst).parent.mkdir(parents=True, exist_ok=True)
    max_w = round(size * 16 / 9)
    vf = (f"scale=w='min({max_w},iw)':h='min({size},ih)':force_original_aspect_ratio=decrease,"
          "scale=trunc(iw/2)*2:trunc(ih/2)*2")
    run_ffmpeg(["-i", src, "-vf", vf, "-c:v", "libvpx-vp9", "-crf", str(crf), "-b:v", "0",
                "-row-mt", "1", "-deadline", "good", "-cpu-used", "2", "-pix_fmt", "yuv420p",
                "-c:a", "libopus", "-b:a", "96k", dst])
    return dst


def work_video_mp4(job):
    src, dst = job
    Path(dst).parent.mkdir(parents=True, exist_ok=True)
    run_ffmpeg(["-i", src, "-c:v", "libx264", "-crf", "23", "-preset", "veryfast",
                "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k",
                "-movflags", "+faststart", dst])
    return dst


def work_copy(job):
    src, dst = job
    Path(dst).parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)
    return dst


WORK = {
    "scene": work_scene, "menu": work_scene, "thumb": work_thumb,
    "fg": work_fg_static, "fg_anim": work_fg_anim, "audio": work_audio,
    "audio_aac": work_audio, "video": work_video, "video_mp4": work_video_mp4,
    "copy": work_copy,
}


def run_task(task):
    """Ejecuta un trabajo y enlaza el resultado al sitio (proceso/hilo)."""
    kind, args, cache_file, dst = task
    try:
        WORK[kind](args)
        dst_path = Path(dst)
        dst_path.parent.mkdir(parents=True, exist_ok=True)
        if dst_path.exists():
            dst_path.unlink()
        try:
            os.link(cache_file, dst_path)
        except OSError:
            shutil.copyfile(cache_file, dst_path)
        return None
    except Exception as exc:  # noqa: BLE001
        return f"{dst}: {type(exc).__name__}: {exc}"


# --------------------------------------------------------------------------
# Fuentes
# --------------------------------------------------------------------------

def subset_fonts(root: Path, out_dir: Path, texts: list[str]) -> dict:
    """NotoSansJP Regular/Bold a WOFF2 con sólo los caracteres usados.

    Devuelve {'regular': ruta relativa, 'bold': …, 'format': 'woff2'|'otf'}.
    Sin fontTools/brotli copia los OTF completos (más peso, mismo resultado).
    """
    out: dict = {}
    chars = set("".join(texts))
    chars |= set(chr(c) for c in range(0x20, 0x7F))
    chars |= set("¿¡«»“”‘’—–…·•×÷°ªº€£¥©®™→←↑↓♪♫★☆✓✕ ")
    try:
        from fontTools import subset  # noqa: F401
        import brotli  # noqa: F401
        have_woff2 = True
    except ImportError:
        have_woff2 = False

    for style, name in (("regular", "NotoSansJP-Regular"), ("bold", "NotoSansJP-Bold")):
        src = root / "game" / "fonts" / f"{name}.otf"
        if not src.is_file():
            continue
        if have_woff2:
            from fontTools import subset as ftsubset
            from fontTools.ttLib import TTFont
            dst = out_dir / f"{name}.woff2"
            if not dst.is_file():
                font = TTFont(str(src))
                options = ftsubset.Options()
                options.flavor = "woff2"
                options.desubroutinize = True
                options.notdef_glyph = True
                options.recommended_glyphs = True
                options.name_IDs = ["*"]
                options.layout_features = ["*"]
                sub = ftsubset.Subsetter(options=options)
                sub.populate(unicodes=sorted(ord(c) for c in chars))
                sub.subset(font)
                font.flavor = "woff2"
                # Fechas fijas: fontTools las actualiza al guardar y eso haría
                # cambiar el SHA-256 del zip en cada reconstrucción.
                font.recalcTimestamp = False
                head = font.get("head")
                if head is not None:
                    head.modified = 0
                    head.created = 0
                out_dir.mkdir(parents=True, exist_ok=True)
                font.save(str(dst))
                font.close()
            out[style] = f"assets/fonts/{name}.woff2"
        else:
            dst = out_dir / f"{name}.otf"
            out_dir.mkdir(parents=True, exist_ok=True)
            if not dst.is_file():
                shutil.copyfile(src, dst)
            out[style] = f"assets/fonts/{name}.otf"
    out["format"] = "woff2" if have_woff2 else "otf"
    license_src = root / "game" / "fonts" / "LICENSE-NotoSansJP.txt"
    if license_src.is_file():
        out_dir.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(license_src, out_dir / "LICENSE-NotoSansJP.txt")
    return out


# --------------------------------------------------------------------------
# Descubrimiento y ejecución
# --------------------------------------------------------------------------

def available_sets(root: Path, defs: dict, wanted: list[str]) -> list[str]:
    base = root / "game" / "images" / "renders"
    present = [s for s in defs["image_sets"] if (base / s).is_dir()]
    if not present:
        raise AssetsError(
            "no hay assets preparados en game/images/renders/.\n"
            "    Ejecuta primero: ./build.sh --assets-only")
    if wanted:
        unknown = [s for s in wanted if s not in defs["image_sets"]]
        if unknown:
            raise AssetsError(f"conjuntos desconocidos: {unknown} (válidos: {defs['image_sets']})")
        missing = [s for s in wanted if s not in present]
        if missing:
            raise AssetsError(f"conjuntos sin assets preparados: {missing} (preparados: {present})")
        return [s for s in defs["image_sets"] if s in wanted]
    return present


def _source_maps(root: Path) -> dict:
    """Por conjunto: {asset_id: ruta original en guion/} (si hay originales)."""
    maps = {}
    renders_root = root / "guion" / "render" / "renders"
    for set_name, (model, variant) in PA.SETS.items():
        src_dir = PA.find_source_dir(renders_root, model)
        if src_dir is None:
            continue
        scenes = dict(PA.discover_scene_renders(src_dir, variant))
        maps[set_name] = {"scenes": scenes, "dir": src_dir, "variant": variant}
    return maps


def build(root: Path, site: Path, defs: dict, opts: Options, *, texts: list[str]) -> dict:
    """Convierte/copia todos los assets al directorio del sitio."""
    size = opts.size
    max_w = round(size * 16 / 9)
    cache = Cache(opts.cache_dir or site.parent / ".cache", root,
                  {"img": f"{size}p-q{opts.quality}", "audio": opts.opus_bitrate, "video": "v1"})
    sets = available_sets(root, defs, opts.sets)
    originals = _source_maps(root)

    jobs: list[dict] = []  # {kind, sources, dst, cache}

    def add(kind, sources, dst_rel, params=None, ext="webp"):
        dst = site / dst_rel
        # Parámetros que afectan al resultado: si cambian, se reconvierte.
        base = {}
        if kind in ("scene", "menu"):
            base = {"max_w": max_w, "max_h": size, "quality": opts.quality}
        elif kind == "thumb":
            base = {"w": opts.thumb_width, "h": round(opts.thumb_width * 9 / 16), "q": 75}
        elif kind in ("fg", "fg_anim"):
            base = {"size": size, "quality": opts.quality}
        elif kind == "audio":
            base = {"fmt": "opus", "bitrate": opts.opus_bitrate}
        elif kind == "audio_aac":
            base = {"fmt": "aac", "bitrate": "64k"}
        elif kind == "video":
            base = {"crf": 32, "size": size}
        base.update(params or {})
        key = cache.key(kind, sources, base)
        cpath = cache.path(kind, key, ext)
        jobs.append({"kind": kind, "dst": dst, "cache": cpath, "sources": sources})

    scenes_out: dict[str, dict] = {}
    fg_out: dict[str, dict] = {}
    counts = {"scene": 0, "thumb": 0, "fg": 0, "fg_anim": 0}

    for set_name in sets:
        src_map = originals.get(set_name, {})
        base = root / "game" / "images" / "renders" / set_name
        for scene_dir in sorted(p for p in base.iterdir()
                                if p.is_dir() and p.name != "fg" and not p.name.startswith("_")):
            asset_id = scene_dir.name
            prepared = scene_dir / f"{asset_id}.jpg"
            original = src_map.get("scenes", {}).get(asset_id)
            src = original if original and original.is_file() else prepared
            if not src.is_file():
                continue
            scenes_out.setdefault(asset_id, {})[set_name] = {
                "img": f"assets/img/{set_name}/{asset_id}.webp",
                "thumb": f"assets/thumb/{set_name}/{asset_id}.webp",
            }
            add("scene", [src], f"assets/img/{set_name}/{asset_id}.webp")
            add("thumb", [src], f"assets/thumb/{set_name}/{asset_id}.webp")
            counts["scene"] += 1
            counts["thumb"] += 1

        fg_base = base / "fg"
        if not fg_base.is_dir():
            continue
        for char_dir in sorted(p for p in fg_base.iterdir() if p.is_dir()):
            char = char_dir.name
            anim = char_dir / "anim.json"
            if anim.is_file():
                meta = json.loads(anim.read_text(encoding="utf-8"))
                frames = [char_dir / f for f in meta.get("frames", [])]
                frames = [f for f in frames if f.is_file()]
                if not frames:
                    continue
                fg_out.setdefault(char, {})[set_name] = f"assets/fg/{set_name}/{char}.webp"
                add("fg_anim", frames + [anim],
                    f"assets/fg/{set_name}/{char}.webp", params={"animated": True})
                counts["fg_anim"] += 1
                continue
            prepared = char_dir / f"{char}.png"
            original = None
            if src_map:
                src_fg_dir = src_map["dir"] / "fg" / char
                if src_fg_dir.is_dir():
                    original = PA.pick_variant(src_fg_dir, char, src_map["variant"])
            src = original if original and original.is_file() else prepared
            if not src.is_file():
                continue
            fg_out.setdefault(char, {})[set_name] = f"assets/fg/{set_name}/{char}.webp"
            add("fg", [src], f"assets/fg/{set_name}/{char}.webp")
            counts["fg"] += 1

    # Fondo del menú principal.
    menu_rel = None
    menu_original = root / "guion" / "render" / "renders" / "00-menu-principal.jpeg"
    menu_prepared = root / "game" / "images" / "gui" / "main_menu_bg.jpg"
    menu_src = menu_original if menu_original.is_file() else menu_prepared
    if menu_src.is_file():
        menu_rel = "assets/img/gui/main_menu_bg.webp"
        add("menu", [menu_src], menu_rel, params={"menu": True})
        # Icono del sitio, derivado del fondo del menú.
        from PIL import Image, ImageOps
        fav = site / "assets" / "favicon.png"
        fav.parent.mkdir(parents=True, exist_ok=True)
        im = Image.open(menu_src).convert("RGB")
        ImageOps.fit(im, (64, 64), method=Image.Resampling.LANCZOS).save(fav, format="PNG")
        im.close()

    # Música BGM.
    bgm_out: dict[str, list[str]] = {}
    bgm_sources = {}
    src_bgm = root / "guion" / "bgm"
    game_bgm = root / "game" / "audio" / "bgm"
    for src in sorted(src_bgm.iterdir()) if src_bgm.is_dir() else []:
        if src.is_file() and src.suffix.lower().lstrip(".") in PA.AUDIO_EXTS:
            bgm_sources[src.stem] = src
    if game_bgm.is_dir():
        for src in sorted(game_bgm.iterdir()):
            if src.is_file() and src.suffix.lower().lstrip(".") in ("opus", "ogg", "mp3"):
                bgm_sources.setdefault(src.stem, src)
    for track, src in sorted(bgm_sources.items()):
        rel = f"assets/bgm/{track}.opus"
        bgm_out[track] = [rel]
        add("audio", [src], rel, ext="opus")
        if opts.legacy_media:
            legacy_rel = f"assets/bgm/{track}.m4a"
            bgm_out[track].append(legacy_rel)
            add("audio_aac", [src], legacy_rel, ext="m4a")

    # Vídeos: copia del WebM preparado; transcodifica el MP4 si falta.
    videos_out: dict[str, list[str]] = {}
    game_videos = root / "game" / "videos"
    src_videos = root / "guion" / "videos"
    video_ids = sorted({p.stem for p in game_videos.glob("*.webm")} |
                       {p.stem for p in src_videos.glob("*.mp4")}) if game_videos.is_dir() or src_videos.is_dir() else []
    for vid in video_ids:
        webm = game_videos / f"{vid}.webm"
        rel = f"assets/video/{vid}.webm"
        dst = site / rel
        videos_out[vid] = [rel]
        if webm.is_file():
            dst.parent.mkdir(parents=True, exist_ok=True)
            if not dst.is_file() or dst.stat().st_mtime < webm.stat().st_mtime:
                shutil.copyfile(webm, dst)
        else:
            mp4 = src_videos / f"{vid}.mp4"
            if mp4.is_file():
                add("video", [mp4], rel, ext="webm")
        if opts.legacy_media:
            mp4_src = src_videos / f"{vid}.mp4"
            if mp4_src.is_file():
                legacy_rel = f"assets/video/{vid}.mp4"
                videos_out[vid].append(legacy_rel)
                add("video_mp4", [mp4_src], legacy_rel, ext="mp4")

    log(f"Assets a convertir: {counts['scene']} escenas + {counts['thumb']} miniaturas, "
        f"{counts['fg']} sprites estáticos, {counts['fg_anim']} animados, "
        f"{len(bgm_sources)} pistas, {len(videos_out)} vídeos")

    # ------------------------------------------------------------------
    # Ejecución con caché
    # ------------------------------------------------------------------
    stats = {"built": 0, "cached": 0, "bytes": 0, "errors": []}

    def job_args(j):
        kind = j["kind"]
        if kind == "scene":
            return (str(j["sources"][0]), str(j["cache"]), max_w, size, opts.quality, False)
        if kind == "menu":
            return (str(j["sources"][0]), str(j["cache"]), max_w, size, opts.quality, True)
        if kind == "thumb":
            return (str(j["sources"][0]), str(j["cache"]), opts.thumb_width,
                    round(opts.thumb_width * 9 / 16), 75)
        if kind == "fg":
            return (str(j["sources"][0]), str(j["cache"]), size, opts.quality)
        if kind == "fg_anim":
            meta = json.loads(j["sources"][-1].read_text(encoding="utf-8"))
            frames = [str(p) for p in j["sources"][:-1]]
            durations = list(meta.get("durations") or [])[: len(frames)]
            while len(durations) < len(frames):
                durations.append(0.1)
            return (frames, durations, str(j["cache"]), opts.quality)
        if kind == "audio":
            return (str(j["sources"][0]), str(j["cache"]), opts.opus_bitrate, "opus")
        if kind == "audio_aac":
            return (str(j["sources"][0]), str(j["cache"]), "64k", "aac")
        if kind == "video":
            return (str(j["sources"][0]), str(j["cache"]), 32, size)
        if kind == "video_mp4":
            return (str(j["sources"][0]), str(j["cache"]))
        raise AssetsError(f"kind desconocido: {kind}")

    pending = [j for j in jobs if not j["cache"].is_file()]
    cached = [j for j in jobs if j["cache"].is_file()]
    stats["cached"] = len(cached)
    for j in cached:
        cache.link(j["cache"], j["dst"])

    log(f"  {len(cached)} en caché, {len(pending)} por convertir")
    jobs_n = opts.jobs or min(16, os.cpu_count() or 2)

    image_tasks = [(j["kind"], job_args(j), str(j["cache"]), str(j["dst"]))
                   for j in pending
                   if j["kind"] in ("scene", "thumb", "fg", "fg_anim", "menu")]
    media_tasks = [(j["kind"], job_args(j), str(j["cache"]), str(j["dst"]))
                   for j in pending
                   if j["kind"] not in ("scene", "thumb", "fg", "fg_anim", "menu")]

    if image_tasks:
        with ProcessPoolExecutor(max_workers=max(1, jobs_n)) as pool:
            for err in pool.map(run_task, image_tasks, chunksize=4):
                if err:
                    stats["errors"].append(err)
    if media_tasks:
        with ThreadPoolExecutor(max_workers=max(1, min(jobs_n, 6))) as pool:
            for err in pool.map(run_task, media_tasks):
                if err:
                    stats["errors"].append(err)
    stats["built"] = len(pending)

    fonts = subset_fonts(root, site / "assets" / "fonts", texts)

    total = 0
    files = 0
    for p in site.rglob("*"):
        if p.is_file():
            total += p.stat().st_size
            files += 1
    stats["bytes"] = total
    stats["files"] = files

    if stats["errors"]:
        for err in stats["errors"][:10]:
            print(f"    ERROR: {err}", file=sys.stderr)
        raise AssetsError(f"{len(stats['errors'])} assets fallaron al convertirse")

    log(f"  Assets listos: {stats['built']} convertidos, {stats['cached']} desde caché, "
        f"{human(total)} en {files} archivos")

    return {
        "sets": sets,
        "scenes": scenes_out,
        "fg": fg_out,
        "menu_bg": menu_rel,
        "bgm": bgm_out,
        "videos": videos_out,
        "fonts": fonts,
        "stats": stats,
    }
