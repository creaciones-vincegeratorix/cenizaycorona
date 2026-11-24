#!/usr/bin/env python3
"""check_i18n.py — Verificación de cobertura de traducciones (Ren'Py strings).

Compara las cadenas traducibles del código fuente (game/**.rpy, excluyendo
game/tl/) con las parejas `old "…" / new "…"` de cada game/tl/<idioma>/.

Uso:
    python3 tools/check_i18n.py            # resumen por idioma
    python3 tools/check_i18n.py --verbose  # lista cada problema
    python3 tools/check_i18n.py english    # solo un idioma

Sale con código 1 si hay problemas.
"""

import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GAME = os.path.join(ROOT, "game")
TL = os.path.join(GAME, "tl")

# Literales que a propósito no se traducen (selector trilingüe, nombres de idioma).
IGNORE = {
    "Español",
    "English",
    "日本語",
    "Elige tu idioma\\nChoose your language\\n言語を選択してください",
    "Puedes cambiarlo después en Preferencias\\nYou can change it later in Preferences\\nあとで「設定」から変更できます",
    # Filas del historial: pura interpolación, sin texto humano.
    "[h.who!t]: [h.what!t]",
    "[h.what!t]",
}

RE_STR = r'"((?:[^"\\]|\\.)*)"'  # literal entre comillas, con escapes
RE_CALL = re.compile(r'(?<![A-Za-z0-9_])_+\(\s*' + RE_STR + r'\s*[\),]')  # _("…") / ___("…")
RE_SAY2 = re.compile(r'^\s*' + RE_STR + r'\s+' + RE_STR + r'\s*$')  # "Nombre" "diálogo"
RE_SAY = re.compile(r'^\s*(?:[A-Za-z_][A-Za-z0-9_]*\s+)?' + RE_STR + r'\s*$')  # kn "…", "…", centered "…"
RE_MENU = re.compile(r'^\s*' + RE_STR + r'\s*(?:\([^)]*\))?\s*(?:if\s+[^:]*)?:\s*$')  # "Opción":
RE_TEXTSTMT = re.compile(r'^\s*(?:text|textbutton|label|input|button)\s+' + RE_STR)
RE_OLDNEW = re.compile(r'^\s*(old|new)\s+' + RE_STR + r'\s*$')

# Declaraciones cuyo literal NO es texto visible (rutas, audio, etc.).
NOT_TEXT = re.compile(r'^\s*(return|jump|call|play|queue|voice|pass)\b')
# Propiedades de pantalla cuyo literal es un identificador/color, no texto.
NOT_TEXT_LINE = re.compile(
    r'^\s*(style|style_prefix|text_style|id|size_group|add|tag|modal|zorder|order|predict|'
    r'variant|layer|properties|has|use|at|xfill|yfill|spacing|font|color|scrollbars)\b'
)

# Líneas de pantalla/código que coinciden con RE_SAY/RE_MENU pero no son diálogo.
SKIP_LINE_PREFIXES = ("#",)


def unescape(s):
    return s.replace('\\"', '"').replace("\\n", "\n").replace("\\\\", "\\")


def iter_source_files():
    for dirpath, dirnames, filenames in os.walk(GAME):
        dirnames[:] = [d for d in dirnames if d != "tl" and d != "saves" and d != "cache"]
        for fn in sorted(filenames):
            if fn.endswith(".rpy") and not fn.startswith("test_"):
                yield os.path.join(dirpath, fn)


def extract(path):
    """Extrae las cadenas traducibles (literales crudos) de un .rpy."""
    out = []
    with open(path, encoding="utf-8") as f:
        for lineno, line in enumerate(f, 1):
            stripped = line.strip()
            if stripped.startswith(SKIP_LINE_PREFIXES) or NOT_TEXT.match(line) or NOT_TEXT_LINE.match(line):
                continue
            found = [m.group(1) for m in RE_CALL.finditer(line)]
            if not found:
                m2 = RE_SAY2.match(line)
                mt = RE_TEXTSTMT.match(line)
                m = m2 or RE_MENU.match(line) or RE_SAY.match(line) or mt
                if m:
                    found = [g for g in m.groups() if g is not None]
            for raw in found:
                # Los literales `_()` siempre son traducibles; el filtro de
                # solo-puntuación se aplica a diálogo/menús.
                if raw and raw not in IGNORE and not (
                    not RE_CALL.search(line)
                    and re.fullmatch(r'[\s\W_]*', raw.replace("\\n", ""))
                ):
                    out.append((raw, lineno))
    return out


def load_lang(lang):
    """Carga {old_raw: [new_raw, ...]} de game/tl/<lang>/**/*.rpy."""
    pairs = {}
    base = os.path.join(TL, lang)
    for dirpath, _, filenames in os.walk(base):
        for fn in sorted(filenames):
            if not fn.endswith((".rpy", ".rpym")):
                continue
            path = os.path.join(dirpath, fn)
            with open(path, encoding="utf-8") as f:
                for line in f:
                    m = RE_OLDNEW.match(line)
                    if m:
                        kind, raw = m.group(1), m.group(2)
                        if kind == "old":
                            pairs.setdefault(raw, [])
                            last = raw
                        else:
                            pairs.setdefault(last, []).append(raw)
    return pairs


def markup_tokens(s):
    return re.findall(r'\{[^}]*\}|\[[^\]]*\]', s)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    verbose = "--verbose" in sys.argv

    src = {}
    for path in iter_source_files():
        rel = os.path.relpath(path, ROOT)
        for raw, lineno in extract(path):
            src.setdefault(raw, []).append((rel, lineno))

    langs = args or sorted(
        d for d in os.listdir(TL) if os.path.isdir(os.path.join(TL, d))
    ) if os.path.isdir(TL) else []

    print(f"Cadenas traducibles en fuente: {len(src)}")
    failed = False

    for lang in langs:
        pairs = load_lang(lang)
        missing = sorted(r for r in src if r not in pairs)
        empty = sorted(r for r, news in pairs.items() if not any(n.strip() for n in news))
        stale = sorted(r for r in pairs if r not in src)
        conflict = sorted(
            r for r, news in pairs.items()
            if len(set(n for n in news if n.strip())) > 1
        )
        bad_markup = sorted(
            r for r, news in pairs.items()
            if r in src and any(markup_tokens(r) != markup_tokens(n) for n in news if n.strip())
        )

        problems = missing or empty or stale or conflict or bad_markup
        failed = failed or bool(problems)
        status = "OK" if not problems else "FALLA"
        print(f"\n[{lang}] parejas: {len(pairs)} — {status}")
        print(f"  sin traducir (missing): {len(missing)}")
        print(f"  new vacío:              {len(empty)}")
        print(f"  old huérfano (stale):   {len(stale)}")
        print(f"  old con new en conflicto: {len(conflict)}")
        print(f"  markup desalineado:     {len(bad_markup)}")
        if verbose:
            for title, items in (
                ("MISSING", missing),
                ("EMPTY", empty),
                ("STALE", stale),
                ("CONFLICT", conflict),
                ("MARKUP", bad_markup),
            ):
                for r in items:
                    loc = ", ".join(f"{p}:{n}" for p, n in src.get(r, [])[:3])
                    print(f"    {title}: {unescape(r)[:90]!r}  ({loc})")

    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
