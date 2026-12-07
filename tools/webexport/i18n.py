"""i18n.py — Traducciones de game/tl/<idioma>/ como pares old/new.

Ren'Py traduce este juego por cadena exacta (bloques `translate <idioma>
strings:` con `old "…" / new "…"`). La versión web hace lo mismo: cada texto del
guion y de la interfaz se busca por su cadena española cruda (con etiquetas y
escapes incluidos) y, si no hay traducción, se muestra en español.
"""

from __future__ import annotations

import re
from pathlib import Path

RE_OLDNEW = re.compile(r'^\s*(old|new)\s+"((?:[^"\\]|\\.)*)"\s*$')

LANGS = {"english": "en", "japanese": "ja"}  # el español es la fuente (sin tabla)


def load_language(tl_root: Path, lang_dir: str) -> tuple[dict[str, str], list[str]]:
    """(tabla cruda→traducida, conflictos). La primera ocurrencia gana."""
    table: dict[str, str] = {}
    conflicts: list[str] = []
    base = tl_root / lang_dir
    if not base.is_dir():
        return table, conflicts
    last: str | None = None
    for path in sorted(base.rglob("*.rpy")):
        for raw in path.read_text(encoding="utf-8").splitlines():
            m = RE_OLDNEW.match(raw)
            if not m:
                continue
            kind, text = m.groups()
            if kind == "old":
                last = text
                continue
            if last is None:
                continue
            if last in table:
                if table[last] != text:
                    conflicts.append(last)
            else:
                table[last] = text
            last = None
    return table, conflicts


def load_all(game: Path) -> dict[str, dict]:
    """{ 'en': {'table':…, 'conflicts':…}, 'ja': {…} }"""
    out = {}
    for lang_dir, code in LANGS.items():
        table, conflicts = load_language(game / "tl", lang_dir)
        out[code] = {"table": table, "conflicts": conflicts, "dir": lang_dir}
    return out
