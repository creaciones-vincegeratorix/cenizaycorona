"""pack.py — Escritura del sitio estático, datos JS, zip e informe.

Estructura generada (dentro de build-output/web/<sitio>/):

  index.html            shell HTML (título, versión, carga de datos y motor)
  css/, js/             motor web (plantilla de tools/web/, sin dependencias)
  assets/               imágenes WebP, audio Opus, vídeo WebM y fuentes WOFF2
  data/manifest.js      metadatos: escenas, conjuntos, BGM, vídeos, personajes…
  data/story.js         guion compilado (IR con expresiones ya en JS)
  data/i18n-en.js       traducciones inglesas (se cargan al elegir el idioma)
  data/i18n-ja.js       traducciones japonesas

Todas las rutas son relativas al documento, así que el sitio funciona bajo
cualquier subruta (p. ej. /juegos/visualnovel/cenizaycorona/) y también
abriendo index.html directamente desde el disco.
"""

from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import zipfile
from pathlib import Path

from . import py2js
from .rpy_parse import Label


class PackError(Exception):
    pass


def check_js(files: list[Path]) -> None:
    """`node --check` sobre el motor y los datos generados (si hay node).

    Evita publicar un sitio con un error de sintaxis que sólo se vería en el
    navegador. Sin node se omite (el smoke test lo cubre).
    """
    node = shutil.which("node")
    if not node:
        return
    for path in files:
        if not path.is_file():
            continue
        res = subprocess.run([node, "--check", str(path)], capture_output=True, text=True)
        if res.returncode != 0:
            lines = [l for l in res.stderr.splitlines() if l.strip()]
            raise PackError(f"error de sintaxis JS en {path.name}: {lines[-1] if lines else res.returncode}")


def dump_js(obj) -> str:
    text = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    return text.replace(" ", "\\u2028").replace(" ", "\\u2029")


def write_data(path: Path, var: str, obj) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    body = f"/* Generado por tools/build_web.py — no editar a mano. */\nwindow.{var} = {dump_js(obj)};\n"
    path.write_text(body, encoding="utf-8")
    return path.stat().st_size


# --------------------------------------------------------------------------
# Guion: IR con expresiones Python -> IR con expresiones JS
# --------------------------------------------------------------------------

def emit_stmts(stmts: list[dict], path: str) -> list[dict]:
    out = []
    for st in stmts:
        op = st["op"]
        lineno = st.get("lineno", 0)
        base = {"op": op, "id": st.get("id", "")}
        if op == "say":
            base["t"] = st["text"]
            if st.get("who"):
                kind, value = st["who"]
                base["c" if kind == "c" else "n"] = value
        elif op == "centered":
            base = {"op": "say", "id": st.get("id", ""), "center": 1, "t": st["text"]}
        elif op == "scene":
            base["bg"] = st["bg"]
            base["with"] = st["with"]
        elif op == "show":
            base.update(fg=st["fg"], tag=st["tag"], at=st["at"], **{"with": st["with"]})
        elif op == "hide":
            base.update(tag=st["tag"], **{"with": st["with"]})
        elif op == "py":
            js, video = py2js.statement(st["code"], path, lineno)
            if video is not None:
                base = {"op": "video", "id": st.get("id", ""), "js": video}
            else:
                base["js"] = js
        elif op == "video":
            base["js"] = py2js.expression(st["code"], path, lineno)
        elif op == "if":
            base["branches"] = [
                {"js": py2js.expression(br["cond"], path, lineno) if br["cond"] else None,
                 "body": emit_stmts(br["body"], path)}
                for br in st["branches"]
            ]
        elif op == "while":
            base["js"] = py2js.expression(st["cond"], path, lineno)
            base["body"] = emit_stmts(st["body"], path)
        elif op == "menu":
            base["pre"] = emit_stmts(st["pre"], path)
            base["choices"] = [
                {"op": "choice", "id": ch.get("id", ""), "t": ch["text"],
                 "js": py2js.expression(ch["cond"], path, lineno) if ch["cond"] else None,
                 "body": emit_stmts(ch["body"], path)}
                for ch in st["choices"]
            ]
        elif op == "call":
            base["label"] = st["label"]
            base["args"] = [py2js.expression(a, path, lineno) for a in st["args"]]
        elif op == "jump":
            base["label"] = st["label"]
        elif op == "return":
            base["js"] = py2js.expression(st["expr"], path, lineno) if st["expr"] else None
        elif op == "pause":
            base["sec"] = st["sec"]
        elif op == "fin":
            pass
        else:
            raise ValueError(f"{path}:{lineno}: op desconocida al emitir: {op}")
        out.append(base)
    return out


def emit_story(labels: list[Label]) -> dict:
    story = {"order": [lab.name for lab in labels], "labels": {}}
    for lab in labels:
        story["labels"][lab.name] = {
            "params": [n for n, _ in lab.params],
            "defaults": [py2js.expression(e, lab.path, lab.lineno) for _, e in lab.params],
            "body": emit_stmts(lab.body, lab.path),
        }
    return story


# --------------------------------------------------------------------------
# Manifest
# --------------------------------------------------------------------------

def build_manifest(defs: dict, assets: dict, *, size: int, site_name: str) -> dict:
    scenes = {}
    for key, asset_id in defs["scene_ids"].items():
        entry = assets["scenes"].get(asset_id, {})
        scenes[key] = {
            "id": asset_id,
            "arc": key.split("_", 1)[0][1:],
            "title": defs["scene_titles"].get(key, key),
            "img": {s: v["img"] for s, v in entry.items()},
            "thumb": {s: v["thumb"] for s, v in entry.items()},
        }
    fg = {}
    for char in defs["fg_chars"]:
        fg[char] = {
            "name": defs["fg_names"].get(char, char),
            "img": {s: p for s, p in assets["fg"].get(char, {}).items()},
        }
    bgm = {}
    for tid, arc, title in defs["bgm_catalog"]:
        bgm[tid] = {"title": title, "arc": arc, "src": assets["bgm"].get(tid, [])}
    sets = assets["sets"]
    return {
        "id": site_name,
        "title": defs["config"]["name"],
        "version": defs["config"]["version"],
        "build": f"{size}p",
        "width": 1280,
        "height": 720,
        "languages": ["es", "en", "ja"],
        "imageSets": sets,
        "defaultImageSet": "nanobanana" if "nanobanana" in sets else sets[0],
        "fallbackOrder": [s for s in defs["fallback_order"] if s in sets],
        "setLabels": defs["set_labels"],
        "scenes": scenes,
        "fg": fg,
        "characters": defs["characters"],
        "defaults": defs["defaults"],
        "bgm": bgm,
        "bgmOrder": [t[0] for t in defs["bgm_catalog"]],
        "bgmArcs": defs["bgm_arcs"],
        "bgmMenu": defs["bgm_menu"],
        "bgmChoice": defs["bgm_choice"],
        "sceneBgm": defs["bgm_by_scene"],
        "fade": defs["bgm_fade"],
        "fadeMenu": defs["bgm_fade_menu"],
        "galleryArcs": defs["gallery_arcs"],
        "historyMax": defs["history_max"],
        "videos": assets["videos"],
        "menuBg": assets["menu_bg"],
        "fonts": assets["fonts"],
        "start": "start",
    }


def write_fonts_css(site: Path, fonts: dict) -> None:
    lines = ["/* Generado: fuentes del juego (Noto Sans JP, OFL). */"]
    if fonts.get("regular"):
        lines.append(
            "@font-face{font-family:'VnJP';font-style:normal;font-weight:400;"
            "font-display:swap;src:url('%s') format('%s');}"
            % (Path(fonts["regular"]).name, "woff2" if fonts["format"] == "woff2" else "opentype"))
    if fonts.get("bold"):
        lines.append(
            "@font-face{font-family:'VnJP';font-style:normal;font-weight:700;"
            "font-display:swap;src:url('%s') format('%s');}"
            % (Path(fonts["bold"]).name, "woff2" if fonts["format"] == "woff2" else "opentype"))
    (site / "assets" / "fonts").mkdir(parents=True, exist_ok=True)
    (site / "assets" / "fonts" / "fonts.css").write_text("\n".join(lines) + "\n", encoding="utf-8")


# --------------------------------------------------------------------------
# Sitio + zip
# --------------------------------------------------------------------------

def write_site(root: Path, site: Path, defs: dict, assets: dict, story: dict,
               languages: dict, *, size: int, site_name: str) -> dict:
    web = Path(__file__).resolve().parent.parent / "web"
    if not web.is_dir():
        raise FileNotFoundError(f"falta la plantilla del motor: {web}")
    check_js(sorted(web.rglob("*.js")))
    for path in sorted(web.rglob("*")):
        if path.is_dir():
            continue
        rel = path.relative_to(web)
        dst = site / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        if path.name == "index.html":
            text = path.read_text(encoding="utf-8")
            text = (text.replace("__TITLE__", defs["config"]["name"])
                        .replace("__VERSION__", defs["config"]["version"])
                        .replace("__BUILD__", f"{size}p"))
            dst.write_text(text, encoding="utf-8")
        else:
            shutil.copyfile(path, dst)

    manifest = build_manifest(defs, assets, size=size, site_name=site_name)
    written = {}
    written["manifest"] = write_data(site / "data" / "manifest.js", "VN_MANIFEST", manifest)
    written["story"] = write_data(site / "data" / "story.js", "VN_STORY", story)
    for code, data in languages.items():
        written[f"i18n-{code}"] = write_data(site / "data" / f"i18n-{code}.js",
                                             "VN_I18N_" + code.upper(), data["table"])
    write_fonts_css(site, assets["fonts"])
    write_readme(root, site, defs, size)
    check_js(sorted((site / "data").glob("*.js")))
    return {"manifest": manifest, "data_bytes": sum(written.values())}


def write_readme(root: Path, site: Path, defs: dict, size: int) -> None:
    """LEEME dentro del zip: cómo publicar el sitio en un hosting estático."""
    cfg = defs["config"]
    text = f"""{cfg['name']} — versión web ({size}p)
{'=' * 60}

Versión {cfg['version']}. Sitio estático generado por tools/build_web.py a partir
del proyecto Ren'Py: motor web propio (HTML/CSS/JS, sin dependencias) y assets
en WebP, Opus, WebM y WOFF2.

PUBLICACIÓN
  1. Sube el CONTENIDO de esta carpeta al directorio de tu hosting, por ejemplo
     juegos/visualnovel/cenizaycorona/ en el repositorio de GitHub Pages.
  2. Abre https://<tu-usuario>.github.io/juegos/visualnovel/cenizaycorona/

Todas las rutas son relativas: funciona bajo cualquier subruta o dominio, y
también abriendo index.html directamente desde el disco. No necesita backend,
ni Node, ni cabeceras especiales (COOP/COEP no son necesarias).

PRUEBA EN LOCAL
  python3 -m http.server 8000 --directory <carpeta-padre>
  y abre http://localhost:8000/{site.name}/

DATOS DEL JUGADOR
  Preferencias, progreso de la galería y partidas se guardan en localStorage
  del navegador (por origen). Si no está disponible, el juego sigue en memoria.

COMPATIBILIDAD
  Chrome, Edge, Firefox y Safari recientes. Música Opus: Safari/iOS 18.4+.
  Vídeos WebM: Safari 16+ / iOS 17.4+. El respaldo AAC/MP4 para versiones
  antiguas se genera con --legacy-media (si se incluyó, hay .m4a y .mp4).
  La música empieza tras el primer clic o tecla (política de autoplay).

LICENCIAS
  Tipografía Noto Sans JP: SIL Open Font License (assets/fonts/LICENSE-*.txt).
  El resto del contenido es el del juego original.
"""
    (site / "LEEME.txt").write_text(text, encoding="utf-8")
    license_file = root / "LICENSE"
    if license_file.is_file():
        shutil.copyfile(license_file, site / "LICENSE.txt")


def make_zip(site: Path, zip_path: Path) -> dict:
    """Zip reproducible: entradas ordenadas y marcas de tiempo fijas."""
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    if zip_path.exists():
        zip_path.unlink()
    media = {".webp", ".opus", ".m4a", ".webm", ".mp4", ".png", ".jpg", ".woff2", ".otf", ".ico"}
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for path in sorted(site.rglob("*")):
            if not path.is_file():
                continue
            arcname = str(Path(site.name) / path.relative_to(site))
            info = zipfile.ZipInfo(arcname, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_STORED if path.suffix.lower() in media \
                else zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            info.create_system = 3
            zf.writestr(info, path.read_bytes())
    digest = hashlib.sha256(zip_path.read_bytes()).hexdigest()
    return {"path": str(zip_path), "bytes": zip_path.stat().st_size, "sha256": digest}
