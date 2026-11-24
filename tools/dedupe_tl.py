#!/usr/bin/env python3
"""dedupe_tl.py — Elimina parejas `old`/`new` duplicadas en game/tl/<idioma>/.

Ren'Py aborta si un mismo `old` se define dos veces ("A translation for ...
already exists"). Este script deja la PRIMERA ocurrencia (orden de ruta
estable) y comenta el resto con `##` (comentario Ren'Py). Si dos traducciones
del mismo `old` difieren, se conserva la primera y se lista el conflicto en el
informe para revisión (o desambiguación con {#tag}).

Uso:
    python3 tools/dedupe_tl.py            # aplica cambios
    python3 tools/dedupe_tl.py --dry-run  # solo informa
    python3 tools/dedupe_tl.py english    # un solo idioma
"""

import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TL = os.path.join(ROOT, "game", "tl")

RE_STR = r'"((?:[^"\\]|\\.)*)"'
RE_OLD = re.compile(r'^(\s*)old\s+' + RE_STR + r'\s*$')
RE_NEW = re.compile(r'^(\s*)new\s+' + RE_STR + r'\s*$')


def dedupe_lang(lang, dry_run):
    base = os.path.join(TL, lang)
    seen = {}      # old_raw -> (new_raw, fichero, línea)
    removed = 0
    conflicts = []

    paths = []
    for dirpath, _, filenames in os.walk(base):
        for fn in sorted(filenames):
            if fn.endswith((".rpy", ".rpym")):
                paths.append(os.path.join(dirpath, fn))

    for path in sorted(paths):
        rel = os.path.relpath(path, ROOT)
        with open(path, encoding="utf-8") as f:
            lines = f.readlines()

        out = []
        i = 0
        changed = False
        while i < len(lines):
            m = RE_OLD.match(lines[i])
            if not m:
                out.append(lines[i])
                i += 1
                continue

            # Emparejar `old` con su `new` (las dos líneas siguientes no vacías).
            j = i + 1
            while j < len(lines) and lines[j].strip() == "":
                j += 1
            mn = RE_NEW.match(lines[j]) if j < len(lines) else None
            if not mn:
                out.append(lines[i])
                i += 1
                continue

            old_raw, new_raw = m.group(2), mn.group(2)
            if old_raw not in seen:
                seen[old_raw] = (new_raw, rel, i + 1)
                out.append(lines[i])
                out.append(lines[j])
            else:
                first_new, first_rel, first_line = seen[old_raw]
                if first_new != new_raw:
                    conflicts.append((old_raw, (first_new, first_rel, first_line),
                                      (new_raw, rel, i + 1)))
                out.append("## DUP (dedupe_tl.py, ya traducido en {}:{}) {}\n".format(
                    first_rel, first_line, lines[i].rstrip()))
                out.append("## DUP {}\n".format(lines[j].rstrip()))
                removed += 1
                changed = True

            # Copiar líneas intermedias en blanco y saltar hasta después del new.
            out.extend(lines[i + 1:j])
            i = j + 1

        if changed and not dry_run:
            with open(path, "w", encoding="utf-8") as f:
                f.writelines(out)

    return len(seen), removed, conflicts


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    dry_run = "--dry-run" in sys.argv

    langs = args or sorted(
        d for d in os.listdir(TL) if os.path.isdir(os.path.join(TL, d))
    )

    failed = False
    for lang in langs:
        kept, removed, conflicts = dedupe_lang(lang, dry_run)
        mode = "(dry-run) " if dry_run else ""
        print(f"[{lang}] {mode}únicos: {kept} — duplicados eliminados: {removed}")
        for old_raw, (fn, fl, ln), (fn2, fl2, ln2) in conflicts:
            failed = True
            print(f"  CONFLICTO: {old_raw[:70]!r}")
            print(f"    {fn}:{fl} -> {fn!r}: {fn and fl} = {fn and ln} {fn!r}")
            print(f"    {fn2}:{fl2} = {ln2}")

    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
