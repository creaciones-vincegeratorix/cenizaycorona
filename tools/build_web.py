#!/usr/bin/env python3
"""build_web.py — Genera la versión web (sitio estático) de Ceniza y Corona.

Convierte el guion de game/ a un IR que interpreta un motor web propio (tipo
Tuesday JS, sin dependencias), y los assets a WebP / Opus / WOFF2.

Uso típico:
  python3 tools/build_web.py                       # 720p, WebP 85 %, Opus 96k
  python3 tools/build_web.py --size 1080           # edición 1080p
  python3 tools/build_web.py --size 720,1080       # las dos ediciones
  python3 tools/build_web.py --serve               # probar en local
  python3 tools/build_web.py --smoke               # + smoke test en Chromium

Salidas (por defecto en build-output/web/):
  cenizaycorona/                                  sitio listo para publicar
  VisualNovelAI-<versión>-web-720p.zip            artefacto para la release
  build-report.json                               informe (tamaños, cobertura…)

Para publicarlo: copia el contenido de cenizaycorona/ a la carpeta destino de tu
hosting estático (p. ej. juegos/visualnovel/cenizaycorona/ en el repositorio de
GitHub Pages). Todas las rutas son relativas: funciona bajo cualquier subruta.

Requisitos: Python 3.10+, Pillow y ffmpeg. fontTools+brotli son opcionales
(subconjunto WOFF2 de las fuentes). En Docker lo ejecuta build.sh --target web.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # tools/

from webexport import assets as A  # noqa: E402
from webexport import defs as D  # noqa: E402
from webexport import i18n as I  # noqa: E402
from webexport import pack as PK  # noqa: E402
from webexport import rpy_parse as P  # noqa: E402
from webexport import validate as V  # noqa: E402


def log(msg: str) -> None:
    print(f"==> {msg}", flush=True)


def env_str(name: str, default: str) -> str:
    return os.environ.get(name, "").strip() or default


def parse_args(argv=None):
    ap = argparse.ArgumentParser(
        prog="build_web.py",
        description="Versión web estática de Ceniza y Corona (guion + assets).",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__.split("Uso típico:")[-1])
    ap.add_argument("--root", default=".", help="raíz del repositorio (default: .)")
    ap.add_argument("--output", default="build-output/web",
                    help="carpeta de salida (default: build-output/web)")
    ap.add_argument("--site-dir", default="cenizaycorona",
                    help="nombre de la carpeta del sitio y del zip (default: cenizaycorona)")
    ap.add_argument("--size", default=env_str("IMG_SIZE", "720"),
                    help="altura de las imágenes: 720, 1080 o '720,1080' "
                         "(default: 720, env IMG_SIZE)")
    ap.add_argument("--quality", type=int, default=int(env_str("JPG_QUALITY", "85")),
                    help="calidad WebP 1-100 (default: 85, env JPG_QUALITY)")
    ap.add_argument("--sets", default="",
                    help="conjuntos de imágenes a incluir, separados por comas "
                         "(default: todos los preparados en game/)")
    ap.add_argument("--opus-bitrate", default=env_str("OPUS_BITRATE", "96k"),
                    help="bitrate Opus de la música (default: 96k, env OPUS_BITRATE)")
    ap.add_argument("--jobs", type=int, default=int(env_str("ASSETS_JOBS", "0") or 0),
                    help="procesos de conversión en paralelo (default: nº de CPU)")
    ap.add_argument("--res-tag", default=env_str("RES_TAG", ""),
                    help="etiqueta de edición para el nombre del zip (p. ej. 1080p)")
    ap.add_argument("--legacy-media", action="store_true",
                    help="añade AAC/M4A y MP4 para Safari/iOS antiguos (+~60 MB)")
    ap.add_argument("--clean", action="store_true", help="borra la salida antes de generar")
    ap.add_argument("--no-zip", action="store_true", help="no genera el zip (más rápido)")
    ap.add_argument("--fast", action="store_true",
                    help="omite el recorrido headless del guion (sólo desarrollo)")
    ap.add_argument("--serve", action="store_true",
                    help="sirve la salida por HTTP para probarla (reproduce la subruta)")
    ap.add_argument("--port", type=int, default=8000, help="puerto de --serve (default: 8000)")
    ap.add_argument("--smoke", action="store_true",
                    help="smoke test en Chromium con Playwright (sólo en el host)")
    return ap.parse_args(argv)


def collect_story(root: Path):
    files = [root / "game" / "script.rpy"] + sorted((root / "game" / "scripts").glob("arco_*/*.rpy"))
    labels = []
    for f in files:
        labels.extend(P.parse_labels(f.read_text(encoding="utf-8"),
                                     str(f.relative_to(root))))
    P.assign_ids(labels)
    return labels


def static_asset_sets(root: Path, defs: dict, sets: list[str]):
    """Disponibilidad de archivos en game/ para las comprobaciones estáticas."""
    game = root / "game"
    scenes_with_files = set()
    for key, asset_id in defs["scene_ids"].items():
        for s in sets:
            if (game / "images" / "renders" / s / asset_id / f"{asset_id}.jpg").is_file():
                scenes_with_files.add(key)
                break
    fg_with_files = set()
    for char in defs["fg_chars"]:
        for s in sets:
            fg_dir = game / "images" / "renders" / s / "fg" / char
            if (fg_dir / f"{char}.png").is_file() or (fg_dir / "anim.json").is_file():
                fg_with_files.add(char)
                break
    bgm_files = set()
    for base in (root / "guion" / "bgm", game / "audio" / "bgm"):
        if base.is_dir():
            for p in base.iterdir():
                if p.is_file() and p.suffix.lower().lstrip(".") in ("mp3", "opus", "ogg", "wav"):
                    bgm_files.add(p.stem)
    video_files = set()
    for base, exts in ((game / "videos", (".webm",)), (root / "guion" / "videos", (".mp4", ".webm"))):
        if base.is_dir():
            for p in base.iterdir():
                if p.is_file() and p.suffix.lower() in exts:
                    video_files.add(p.stem)
    return scenes_with_files, fg_with_files, bgm_files, video_files


def main(argv=None) -> int:
    args = parse_args(argv)
    root = Path(args.root).resolve()
    out = Path(args.output)
    if not out.is_absolute():
        out = (root / out).resolve()
    started = time.time()

    if shutil.which("ffmpeg") is None:
        print("ERROR: falta ffmpeg en PATH (o usa ./build.sh --target web)", file=sys.stderr)
        return 2
    try:
        import PIL  # noqa: F401
    except ImportError:
        print("ERROR: falta Pillow (pip install pillow) o usa ./build.sh --target web",
              file=sys.stderr)
        return 2

    sizes = [int(s) for s in str(args.size).split(",") if s.strip()]
    if not sizes or any(s <= 0 for s in sizes):
        print("ERROR: --size debe ser 720, 1080 o una lista '720,1080'", file=sys.stderr)
        return 2
    wanted = [s.strip() for s in args.sets.split(",") if s.strip()]

    log("Leyendo guion y definiciones del juego…")
    labels = collect_story(root)
    defs = D.collect(root)
    languages = I.load_all(root / "game")
    log(f"  {len(labels)} labels, {len(defs['scene_ids'])} escenas, "
        f"{len(defs['bgm_catalog'])} pistas BGM, {len(defs['characters'])} personajes")
    for code, data in languages.items():
        log(f"  traducciones {code}: {len(data['table'])} cadenas")

    sets = A.available_sets(root, defs, wanted)
    log(f"  conjuntos de imágenes: {', '.join(sets)}")

    # ------------------------------------------------------------------
    # Validación
    # ------------------------------------------------------------------
    log("Comprobaciones estáticas…")
    scenes_ok, fg_ok, bgm_ok, videos_ok = static_asset_sets(root, defs, sets)
    ui_strings = V.runtime_strings(Path(__file__).resolve().parent / "web")
    overrides = V.override_strings(Path(__file__).resolve().parent / "web")
    errors, warnings = V.static_checks(
        labels, defs, scenes_with_files=scenes_ok, fg_with_files=fg_ok,
        bgm_files=bgm_ok, video_files=videos_ok, languages=languages,
        ui_strings=ui_strings, overrides=overrides)
    for w in warnings:
        print(f"    AVISO: {w}")
    if errors:
        for e in errors[:30]:
            print(f"    ERROR: {e}", file=sys.stderr)
        print(f"ERROR: {len(errors)} problemas en el guion/assets", file=sys.stderr)
        return 1

    play = None
    if not args.fast:
        log("Recorrido headless del guion (todas las ramas)…")
        play = V.playthrough(labels, defs, max_runs=600, patience=80, quiet=True)
        dead_scenes = [u for u in play["uncovered"]
                       if "_e" in u.split(":", 1)[0] and not u.split(":", 1)[0].startswith("arco")]
        log(f"  {play['runs']} partidas: {play['covered']}/{play['statements']} sentencias, "
            f"{len(play['scenes'])} escenas, {play['menus']} decisiones, "
            f"{len(play['finals'])} finales, {len(play['videos'])} vídeos")
        problems = []
        if play["errors"]:
            problems += play["errors"][:3]
        if dead_scenes:
            problems.append(f"sentencias de escena nunca ejecutadas: {dead_scenes[:8]}")
        if play["scenes_missing"]:
            problems.append(f"escenas nunca visitadas: {play['scenes_missing'][:8]}")
        if len(play["finals"]) < 9:
            problems.append(f"sólo se alcanzaron {len(play['finals'])} finales de 9")
        if len(play["videos"]) < 4:
            problems.append("faltan vídeos de intro/finales en el recorrido")
        if problems:
            for p in problems:
                print(f"    ERROR: {p}", file=sys.stderr)
            return 1
        log(f"  Guion completo y coherente ({len(play['uncovered'])} sentencias defensivas "
            "de los enrutadores no se ejecutan, igual que en Ren'Py)")

    # ------------------------------------------------------------------
    # Generación por edición (720p / 1080p)
    # ------------------------------------------------------------------
    if args.clean:
        for path in out.glob("*"):
            if path.name == ".cache":
                continue  # la caché de conversión se conserva a propósito
            if path.is_dir():
                shutil.rmtree(path)
            else:
                path.unlink()

    story = PK.emit_story(labels)
    # Todo el texto del juego (y sus traducciones) define el subconjunto de fuentes.
    raw_texts = []
    for lab in labels:
        for st in V.walk_stmts(lab.body):
            if st.get("op") in ("say", "centered", "choice"):
                raw_texts.append(st.get("text") or st.get("t") or "")
            if st.get("op") == "say" and st.get("who") and st["who"][0] == "n":
                raw_texts.append(st["who"][1])
    raw_texts += [c["name"] for c in defs["characters"].values()]
    raw_texts += list(defs["scene_titles"].values())
    raw_texts += [t[2] for t in defs["bgm_catalog"]]
    raw_texts += list(ui_strings)
    for data in languages.values():
        raw_texts += list(data["table"].values())

    editions = []
    for size in sizes:
        log(f"Edición {size}p (WebP {args.quality}, Opus {args.opus_bitrate})…")
        site = out / (f"{size}p" if len(sizes) > 1 else "") / args.site_dir
        if site.exists():
            shutil.rmtree(site)
        site.mkdir(parents=True, exist_ok=True)
        opts = A.Options(size=size, quality=args.quality, opus_bitrate=args.opus_bitrate,
                         jobs=args.jobs, legacy_media=args.legacy_media,
                         clean=args.clean, sets=wanted, cache_dir=out / ".cache")
        built = A.build(root, site, defs, opts, texts=raw_texts)
        written = PK.write_site(root, site, defs, built, story, languages,
                                size=size, site_name=args.site_dir)
        tag = args.res_tag or f"{size}p"
        zip_name = f"{defs['config']['build_name']}-{defs['config']['version']}-{tag}-web.zip"
        zip_info = None
        if not args.no_zip:
            zip_info = PK.make_zip(site, out / zip_name)
            log(f"  ZIP: {Path(zip_info['path']).name} ({A.human(zip_info['bytes'])})")
        editions.append({
            "size": size, "site": str(site), "zip": zip_info,
            "stats": built["stats"], "sets": built["sets"],
            "manifest_counts": {
                "scenes": len(written["manifest"]["scenes"]),
                "fg": len(written["manifest"]["fg"]),
                "bgm": len(written["manifest"]["bgm"]),
                "videos": len(written["manifest"]["videos"]),
            },
        })

    report = {
        "game": defs["config"], "editions": editions, "warnings": warnings,
        "playthrough": play, "seconds": round(time.time() - started, 1),
    }
    out.mkdir(parents=True, exist_ok=True)
    (out / "build-report.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False, default=str), encoding="utf-8")

    log(f"Listo en {time.time() - started:.0f} s. Informe: {out / 'build-report.json'}")
    for ed in editions:
        print(f"  sitio: {ed['site']}")
        if ed["zip"]:
            print(f"  zip:   {ed['zip']['path']}  sha256 {ed['zip']['sha256'][:16]}…")

    if args.smoke:
        from webexport import smoke_browser
        for ed in editions:
            log(f"Smoke test en Chromium ({ed['size']}p)…")
            ok = smoke_browser.run(Path(ed["site"]), quiet=False)
            if not ok:
                return 1

    if args.serve:
        import functools
        import http.server
        import socketserver
        handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(out))
        socketserver.TCPServer.allow_reuse_address = True
        with socketserver.TCPServer(("127.0.0.1", args.port), handler) as httpd:
            for ed in editions:
                rel = Path(ed["site"]).relative_to(out)
                print(f"  http://127.0.0.1:{args.port}/{rel.as_posix()}/")
            print("  (Ctrl+C para parar)")
            try:
                httpd.serve_forever()
            except KeyboardInterrupt:
                pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
