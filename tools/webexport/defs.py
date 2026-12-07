"""defs.py — Datos del juego: personajes, imágenes, BGM, galería y defaults.

Los bloques `init python` del proyecto se ejecutan en un sandbox de Python con
`renpy`, `persistent`, `config` y `store` simulados. Así el exportador reutiliza
exactamente la misma lógica que el juego (mapa escena→pista BGM, catálogo de la
sala de música, títulos de escena, cadena de respaldo de conjuntos, …) en lugar
de reimplementarla y arriesgarse a que diverja.

Sólo se leen datos: ninguna función del sandbox se ejecuta con efectos reales
sobre el sistema (renpy.music.play, renpy.restart_interaction, etc. son no-ops).
"""

from __future__ import annotations

import ast
import json
import os
import re
from pathlib import Path
from types import SimpleNamespace

from .rpy_parse import strip_comment

# Archivos con definiciones que el exportador necesita (no los arcos: ésos son
# guion puro y los procesa rpy_parse).
DEF_FILES = (
    "script.rpy",
    "scripts/personajes.rpy",
    "scripts/imagenes.rpy",
    "scripts/bgm.rpy",
    "scripts/videos.rpy",
    "scripts/galeria.rpy",
    "scripts/historial.rpy",
)


class DefsError(Exception):
    pass


class Character:
    def __init__(self, name=None, **kwargs):
        self.name = name
        self.color = kwargs.get("color", "#ffffff")
        self.italic = bool(kwargs.get("what_italic", False))


class _Displayable:
    def __init__(self, **kwargs):
        pass


def init_python_blocks(text: str) -> list[str]:
    """Cuerpos (dedentados) de los bloques `init [N] python:` de un .rpy."""
    lines = text.splitlines()
    blocks = []
    i = 0
    while i < len(lines):
        if re.match(r"^init(\s+-?\d+)?\s+python\s*:\s*$", lines[i]):
            body = []
            i += 1
            while i < len(lines):
                raw = lines[i]
                if raw.strip() and len(raw) - len(raw.lstrip(" ")) < 4:
                    break
                body.append(raw[4:] if len(raw) >= 4 else raw.lstrip(" "))
                i += 1
            blocks.append("\n".join(body))
        else:
            i += 1
    return blocks


def make_sandbox(root: Path):
    """Namespace con stubs de Ren'Py para ejecutar los init python."""
    game = root / "game"
    config = SimpleNamespace(
        basedir=str(root), searchpath=[], history_callbacks=[],
        developer=False, name="", version="",
    )
    persistent = SimpleNamespace(
        image_set="nanobanana", vn_show_fg=False, vn_language_chosen=False,
        vn_seen_scenes=[], vn_seen_scene_fgs={}, vn_history_log=[],
    )
    store = SimpleNamespace()
    prefs = SimpleNamespace(language=None)

    def loadable(path: str) -> bool:
        for base in [game, *[Path(p) for p in config.searchpath]]:
            if (base / path).is_file():
                return True
        return False

    renpy = SimpleNamespace(loadable=loadable, Displayable=_Displayable)

    def _text(s):
        return s

    ns = {
        "__builtins__": __builtins__,
        "renpy": renpy, "config": config, "persistent": persistent,
        "store": store, "_preferences": prefs,
        "_": _text, "___": _text, "Character": Character,
        "os": os, "json": json,
    }
    return ns, config, persistent


def parse_config(game: Path) -> dict:
    options = (game / "options.rpy").read_text(encoding="utf-8")
    name = re.search(r'^define config\.name = _\("([^"]+)"\)', options, re.M)
    version = re.search(r'^define config\.version = "([^"]+)"', options, re.M)
    build = re.search(r'^define build\.name = "([^"]+)"', options, re.M)
    return {
        "name": name.group(1) if name else "Visual Novel",
        "version": version.group(1) if version else "0.0.0",
        "build_name": build.group(1) if build else "VisualNovelAI",
    }


def collect(root: Path) -> dict:
    """Devuelve todos los datos que el exportador y el motor necesitan."""
    game = root / "game"
    ns, config, persistent = make_sandbox(root)

    characters: dict[str, dict] = {}
    defaults: dict[str, object] = {}
    images_bg: dict[str, str] = {}   # clave de label -> asset id del render
    images_fg: list[str] = []

    files = [game / f for f in DEF_FILES if (game / f).is_file()]
    arc_files = sorted((game / "scripts").glob("arco_*/*.rpy"))

    for path in files + arc_files:
        text = path.read_text(encoding="utf-8")
        # Sólo el guion (script.rpy + arcos) define variables de la historia;
        # los `default` de las pantallas (galería, música…) son locales a ellas.
        story_file = path in arc_files or path.name == "script.rpy"
        for lineno, raw in enumerate(text.splitlines(), 1):
            line = strip_comment(raw).strip()
            if not line:
                continue
            m = re.match(r"^define\s+([A-Za-z_]\w*)\s*=\s*(.+)$", line)
            if m and m.group(2).lstrip().startswith("Character("):
                try:
                    ch = eval(m.group(2), dict(ns))  # noqa: S307 - código del propio proyecto
                except Exception as exc:  # noqa: BLE001
                    raise DefsError(f"{path}:{lineno}: personaje inválido: {exc}")
                characters[m.group(1)] = {
                    "name": ch.name, "color": ch.color, "italic": ch.italic,
                }
                continue
            m = re.match(r"^default\s+([A-Za-z_]\w*)\s*=\s*(.+)$", line)
            if m and story_file:
                try:
                    defaults[m.group(1)] = ast.literal_eval(m.group(2))
                except (ValueError, SyntaxError) as exc:
                    raise DefsError(f"{path}:{lineno}: default inválido: {exc}")
                continue
            m = re.match(r"^image\s+(bg|fg)\s+(\w+)\s*=\s*(.+)$", line)
            if m:
                kind, key, rhs = m.groups()
                if kind == "fg":
                    images_fg.append(key)
                    continue
                sid = re.search(r"scene_id=['\"]([^'\"]+)['\"]", rhs)
                if sid:
                    images_bg[key] = sid.group(1)

    for path in files:
        for idx, block in enumerate(init_python_blocks(path.read_text(encoding="utf-8"))):
            try:
                exec(compile(block, str(path), "exec"), ns)  # noqa: S102 - proyecto propio
            except Exception as exc:  # noqa: BLE001
                raise DefsError(f"{path}: init python #{idx + 1}: {type(exc).__name__}: {exc}")

    def need(name):
        if name not in ns:
            raise DefsError(f"falta la definición {name} en los init python")
        return ns[name]

    bgm_menu = "bgm_00_menu_ceniza_y_corona"
    bgm_choice = "bgm_00_silencio_tenso"

    return {
        "config": parse_config(game),
        "characters": characters,
        "defaults": defaults,
        "images_bg": images_bg,
        "images_fg": images_fg,
        "scene_ids": dict(need("VN_SCENE_IDS")),
        "image_sets": list(need("VN_IMAGE_SETS")),
        "set_labels": dict(need("VN_IMAGE_SET_LABELS")),
        "fallback_order": list(need("VN_FALLBACK_ORDER")),
        "fg_chars": list(need("VN_FG_CHARS")),
        "bgm_by_scene": dict(need("VN_BGM_BY_SCENE")),
        "bgm_menu": bgm_menu,
        "bgm_choice": bgm_choice,
        "bgm_catalog": [list(t) for t in ns["vn_bgm_catalog"]()],
        "bgm_arcs": [list(t) for t in ns["vn_bgm_arcs"]()],
        "bgm_fade": float(ns.get("VN_BGM_FADE", 1.5)),
        "bgm_fade_menu": float(ns.get("VN_BGM_FADE_MENU", 0.8)),
        "scene_titles": dict(need("VN_SCENE_TITLES")),
        "fg_names": dict(need("VN_FG_CHAR_NAMES")),
        "gallery_arcs": [list(t) for t in ns["vn_gallery_arcs"]()],
        "history_max": int(ns.get("VN_HISTORY_MAX", 1000)),
    }
