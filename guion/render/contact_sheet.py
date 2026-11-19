#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
contact_sheet.py — Mapa de contactos (contact sheet) de los renders de "Ceniza y Corona".

Recorre la carpeta de salida de `batch_render.py` (p. ej. `renders/qwen` o
`renders/minimax`) y compone hojas de miniaturas etiquetadas, agrupadas por arco
(incluyendo los personajes foreground transparentes `fg`), para escanear el
resultado de un vistazo.

Dos disposiciones:
  * grid       — una celda por imagen (prompt x variante)
  * variations — una fila por prompt y una columna por variante (para comparar semillas)

Las imágenes RGBA transparentes se dibujan sobre un damero gris para verificar
visualmente la transparencia. Las imágenes que falten se dibujan como caja de
posición (o se omiten).

Ejemplos
--------
# Hojas por arco (incluyendo personajes FG) para Qwen
python3 contact_sheet.py --renders renders/qwen --out-dir renders/qwen/_contact_sheets

# Estado del lote sin dibujar nada
python3 contact_sheet.py --renders renders/qwen --status

# Comparar variantes de un solo prompt
python3 contact_sheet.py --renders renders/qwen --layout variations \
    --ids fg-eberardo --variants 3
"""

from __future__ import annotations

import argparse
import json
import logging
import re
import sys
from collections import defaultdict
from pathlib import Path
from typing import Dict, List, Optional, Tuple

logger = logging.getLogger("contact_sheet")

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:  # pragma: no cover
    sys.exit("Se necesita Pillow: pip install pillow")


SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_JSON = SCRIPT_DIR / "prompts.json"

ARCO_ORDER = ["fg", "0", "1", "2", "3", "4", "5", "6", "6b", "6c", "7"]
ARCO_TITLES = {
    "fg": "FG · Personajes (transparentes)",
    "0": "0 · Introducción",
    "1": "1 · Un nuevo mundo",
    "2": "2 · Escape",
    "3": "3 · Viaje al continente demoníaco",
    "4": "4 · Logro ser el señor demonio",
    "5": "5 · Guerra contra los humanos",
    "6": "6 · Overlord (final)",
    "6b": "6b · Héroe victoria (final)",
    "6c": "6c · Héroe muere y paz (final)",
    "7": "7 · Finales malos",
}

PAD = 10            # margen entre celdas
MARGIN = 24         # margen de página
LABEL_H = 30        # altura de la etiqueta bajo cada miniatura
HEADER_H = 56       # cabecera de página
BG = (26, 26, 30)
CELL_BG = (44, 44, 50)
CHECK_A = (56, 56, 64)
CHECK_B = (78, 78, 88)
PLACEHOLDER_BG = (34, 34, 40)
PLACEHOLDER_LINE = (92, 92, 104)
TEXT = (214, 214, 222)
TEXT_DIM = (138, 138, 150)
ACCENT = (196, 138, 78)


# --------------------------------------------------------------------------- #
# Descubrimiento de renders
# --------------------------------------------------------------------------- #

def arco_of(prompt_id: str) -> str:
    """fg-eberardo -> 'fg' ; a6b-e3.1-s1-... -> '6b'."""
    if prompt_id.startswith("fg-"):
        return "fg"
    m = re.match(r"^a([0-9]+[a-z]?)-", prompt_id)
    return m.group(1) if m else "?"


def variant_of(path: Path) -> int:
    """<id>-v03.png -> 3 ; <id>.png -> 1."""
    m = re.search(r"-v(\d+)$", path.stem)
    return int(m.group(1)) if m else 1


def _is_valid_render_png(png: Path) -> bool:
    name = png.name
    return not (name.endswith(".tmp.png") or name.endswith(".raw.png"))


def discover(renders: Path) -> Dict[str, Dict[int, Path]]:
    """
    {prompt_id: {variante: ruta_png}} ordenado por id.
    Soporta tanto `<renders>/<scene_id>/*.png` como `<renders>/fg/<char_id>/*.png`.
    """
    found: Dict[str, Dict[int, Path]] = defaultdict(dict)
    if not renders.exists():
        return dict(found)
    for folder in sorted(p for p in renders.iterdir() if p.is_dir()):
        if folder.name.startswith("_"):
            continue
        if folder.name == "fg":
            for char_dir in sorted(p for p in folder.iterdir() if p.is_dir()):
                if char_dir.name.startswith("_"):
                    continue
                pid = char_dir.name if char_dir.name.startswith("fg-") else f"fg-{char_dir.name}"
                for png in sorted(char_dir.glob("*.png")):
                    if _is_valid_render_png(png):
                        found[pid][variant_of(png)] = png
            continue
        for png in sorted(folder.glob("*.png")):
            if _is_valid_render_png(png):
                found[folder.name][variant_of(png)] = png
    return dict(sorted(found.items()))


def from_manifest(
    json_path: Path,
    variants: Optional[int],
    only: str = "all",
) -> Dict[str, Dict[int, Optional[Path]]]:
    """Ordena y completa el plan: personajes FG + escenas del JSON."""
    data = json.loads(json_path.read_text("utf-8"))
    default_n = int(data.get("defaults", {}).get("variants", 1))
    plan: Dict[str, Dict[int, Optional[Path]]] = {}

    if only in ("all", "fg"):
        chars = data.get("characters", {}) or {}
        if isinstance(chars, dict):
            n_char = variants if variants else default_n
            for char_key in chars:
                pid = char_key if char_key.startswith("fg-") else f"fg-{char_key}"
                plan[pid] = {k: None for k in range(1, max(1, n_char) + 1)}
        for item in data.get("fg_characters", []) or []:
            pid = item["id"]
            if not pid.startswith("fg-"):
                pid = f"fg-{pid}"
            n = variants if variants else int(item.get("variants", default_n))
            plan[pid] = {k: None for k in range(1, max(1, n) + 1)}

    if only in ("all", "scenes"):
        for item in data.get("images", []) or []:
            pid = item["id"]
            n = int(item.get("variants", default_n))
            if variants:
                n = variants                      # --variants manda sobre el JSON
            plan[pid] = {k: None for k in range(1, max(1, n) + 1)}

    return plan


def load_titles(renders: Path) -> Dict[str, str]:
    """Lee los `.json` de metadatos para usar el título del guion."""
    titles: Dict[str, str] = {}
    if not renders.exists():
        return titles
    for meta in renders.rglob("*.json"):
        if meta.name.startswith("_") or meta.name == "contact_sheet_index.json":
            continue
        try:
            data = json.loads(meta.read_text("utf-8"))
        except Exception:
            continue
        pid = data.get("id") or meta.parent.name
        titles.setdefault(pid, data.get("titulo", ""))
    return titles


# --------------------------------------------------------------------------- #
# Dibujo
# --------------------------------------------------------------------------- #

def font(size: int) -> ImageFont.FreeTypeFont:
    for name in ("DejaVuSans.ttf", "LiberationSans-Regular.ttf", "Arial.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except Exception:
            continue
    return ImageFont.load_default()


F_LABEL = font(13)
F_SMALL = font(11)
F_HEADER = font(20)


def _checkerboard(w: int, h: int, sq: int = 12) -> Image.Image:
    """Fondo ajedrezado para evidenciar transparencia en sprites RGBA."""
    im = Image.new("RGB", (w, h), CHECK_A)
    d = ImageDraw.Draw(im)
    for y in range(0, h, sq):
        row_shift = (y // sq) % 2
        for x in range(0, w, sq):
            if ((x // sq) + row_shift) % 2 == 1:
                d.rectangle([x, y, min(w - 1, x + sq - 1), min(h - 1, y + sq - 1)], fill=CHECK_B)
    return im


def fit_thumb(img: Image.Image, w: int, h: int, bg: Tuple[int, int, int]) -> Image.Image:
    """Miniatura sin deformar, centrada (con damero si tiene transparencia RGBA)."""
    has_alpha = "A" in img.getbands() or img.mode == "P" and "transparency" in img.info
    if has_alpha:
        base = _checkerboard(w, h).convert("RGBA")
        copy = img.convert("RGBA")
        copy.thumbnail((w, h), Image.LANCZOS)
        x = (w - copy.width) // 2
        y = (h - copy.height) // 2
        base.alpha_composite(copy, dest=(x, y))
        return base.convert("RGB")

    out = Image.new("RGB", (w, h), bg)
    copy = img.convert("RGB")
    copy.thumbnail((w, h), Image.LANCZOS)
    out.paste(copy, ((w - copy.width) // 2, (h - copy.height) // 2))
    return out


def placeholder(w: int, h: int, label: str) -> Image.Image:
    im = Image.new("RGB", (w, h), PLACEHOLDER_BG)
    d = ImageDraw.Draw(im)
    d.rectangle([1, 1, w - 2, h - 2], outline=PLACEHOLDER_LINE, width=1)
    # aspa tenue para marcar hueco
    d.line([8, 8, w - 9, h - 9], fill=(58, 58, 68), width=1)
    d.line([w - 9, 8, 8, h - 9], fill=(58, 58, 68), width=1)
    txt = label
    tw = d.textlength(txt, font=F_SMALL)
    d.text(((w - tw) // 2, h // 2 - 8), txt, font=F_SMALL, fill=(84, 84, 96))
    return im


def cell(path: Optional[Path], w: int, h: int, label: str,
         missing: str) -> Optional[Image.Image]:
    if path and path.exists():
        try:
            with Image.open(path) as opened:
                thumb = fit_thumb(opened, w, h, CELL_BG)
        except Exception:
            thumb = placeholder(w, h, "ilegible")
    else:
        if missing == "skip":
            return None
        thumb = placeholder(w, h, "pendiente")
    block = Image.new("RGB", (w, h + LABEL_H), BG)
    block.paste(thumb, (0, 0))
    d = ImageDraw.Draw(block)
    d.rectangle([0, h, w, h + LABEL_H], fill=(18, 18, 22))
    shown = label if len(label) <= 40 else label[:39] + "…"
    d.text((6, h + 8), shown, font=F_LABEL, fill=TEXT)
    return block


def page(title: str, cells: List[Optional[Image.Image]], cols: int, rows: int,
         cell_w: int, cell_h: int, subtitle: str = "") -> Image.Image:
    width = MARGIN * 2 + cols * cell_w + (cols - 1) * PAD
    height = (MARGIN * 2 + HEADER_H
              + rows * (cell_h + LABEL_H) + (rows - 1) * PAD)
    sheet = Image.new("RGB", (width, height), BG)
    d = ImageDraw.Draw(sheet)
    d.text((MARGIN, 14), title, font=F_HEADER, fill=TEXT)
    if subtitle:
        d.text((MARGIN, 40), subtitle, font=F_SMALL, fill=TEXT_DIM)
    for i, c in enumerate(cells):
        if c is None:
            continue
        r, col = divmod(i, cols)
        x = MARGIN + col * (cell_w + PAD)
        y = MARGIN + HEADER_H + r * (cell_h + LABEL_H + PAD)
        sheet.paste(c, (x, y))
    d.rectangle([0, 0, width - 1, height - 1], outline=(70, 70, 80), width=1)
    return sheet


# --------------------------------------------------------------------------- #
# Lógica
# --------------------------------------------------------------------------- #

def short_label(pid: str, variant: int, total_variants: int) -> str:
    if pid.startswith("fg-"):
        base = f"FG {pid[3:]}"
    else:
        base = pid.split("-", 1)[-1]       # a3-e4.4-s2-mentira -> e4.4-s2-mentira
    return f"{base} v{variant:02d}" if total_variants > 1 else base


def build_grid(items: List[Tuple[str, int, Optional[Path]]], total_variants: int,
               args, out_dir: Path, group_name: str, page_no: int) -> Optional[Image.Image]:
    cells = []
    for pid, var, path in items:
        label = short_label(pid, var, total_variants)
        cells.append(cell(path, args.thumb_w, args.thumb_h, label, args.missing))
    cells = [c for c in cells if c is not None] if args.missing == "skip" else cells
    if not cells:
        return None
    shown = sum(1 for c in cells if c is not None)
    cols = min(args.cols, max(1, len(cells)))
    rows = min(args.rows, max(1, (len(cells) + cols - 1) // cols))
    subtitle = f"{shown} imágenes · {cols}x{rows} · {args.thumb_w}x{args.thumb_h}"
    return page(group_name, cells, cols, rows,
                args.thumb_w, args.thumb_h, subtitle)


def build_variations(pid: str, vars_map: Dict[int, Optional[Path]], args) -> Optional[Image.Image]:
    max_var = args.variants or (max(vars_map) if vars_map else 1)
    cells = []
    for k in range(1, max_var + 1):
        p = vars_map.get(k)
        label = f"v{k:02d}" + ("" if p else "  (pendiente)")
        cells.append(cell(p, args.thumb_w, args.thumb_h, label, args.missing))
    cells = [c for c in cells if c is not None] if args.missing == "skip" else cells
    if not cells:
        return None
    cols = min(len(cells), args.cols)
    rows = (len(cells) + cols - 1) // cols
    hechas = sum(1 for p in vars_map.values() if p and Path(p).exists())
    title = f"{args.title_prefix} · {pid}"
    subtitle = f"{hechas}/{max_var} variantes renderizadas"
    return page(title, cells, cols, rows, args.thumb_w, args.thumb_h, subtitle)


def group_key(pid: str, group_by: str) -> str:
    if group_by == "none":
        return "all"
    if group_by == "arco":
        return arco_of(pid)
    if pid.startswith("fg-"):
        return "fg"
    # escena: arco + escena (a3-e4.4-s2-x -> a3-e4.4)
    parts = pid.split("-")
    return "-".join(parts[:2]) if len(parts) >= 2 else pid


def main(argv: Optional[List[str]] = None) -> int:
    p = argparse.ArgumentParser(
        description="Compone contact sheets de los renders de Ceniza y Corona.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    p.add_argument("--renders", default="renders", help="carpeta de salida del modelo")
    p.add_argument("--json", dest="json_path", default=str(DEFAULT_JSON),
                   help="JSON de prompts: define el plan completo aunque falten renders")
    p.add_argument("--out-dir", default=None,
                   help="salida de las hojas (default: <renders>/_contact_sheets)")
    p.add_argument("--title-prefix", default="Ceniza y Corona",
                   help="prefijo de cabecera de cada hoja (p. ej. 'Ceniza y Corona [qwen]')")
    p.add_argument("--only", choices=["all", "fg", "scenes"], default="all",
                   help="incluir todos los prompts, solo personajes FG o solo escenas")
    p.add_argument("--layout", choices=["grid", "variations"], default="grid")
    p.add_argument("--group-by", choices=["arco", "escena", "none"], default="arco")
    p.add_argument("--cols", type=int, default=6, help="columnas por hoja")
    p.add_argument("--rows", type=int, default=5, help="filas por hoja")
    p.add_argument("--thumb-w", type=int, default=320)
    p.add_argument("--thumb-h", type=int, default=320)
    p.add_argument("--missing", choices=["placeholder", "skip"], default="placeholder",
                   help="qué hacer con las imágenes que aún no existen")
    p.add_argument("--variants", type=int, default=None,
                   help="nº de columnas de variante en layout variations (default: las que haya)")
    p.add_argument("--ids", nargs="*", default=None, help="solo estos prompts")
    p.add_argument("--arco", nargs="*", default=None, help="solo estos arcos (incluye 'fg')")
    p.add_argument("--status", action="store_true",
                   help="imprime el estado del lote y termina, sin dibujar")
    p.add_argument("--index", default=None,
                   help="ruta de un JSON índice (default: <out-dir>/contact_sheet_index.json)")
    p.add_argument("--log-level", default="DEBUG", choices=["DEBUG", "INFO", "WARNING", "ERROR"])
    args = p.parse_args(argv)

    if not logging.getLogger().handlers:
        logging.basicConfig(
            level=getattr(logging, args.log_level.upper(), logging.DEBUG),
            format="%(asctime)s [%(levelname)-5s] [%(name)s] %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
            stream=sys.stdout,
        )
        logging.getLogger("PIL").setLevel(logging.WARNING)

    renders = Path(args.renders)
    out_dir = Path(args.out_dir) if args.out_dir else renders / "_contact_sheets"
    rendered = discover(renders)
    _ = load_titles(renders)

    # El plan completo sale del JSON; encima se pegan las imágenes que ya existan.
    found: Dict[str, Dict[int, Optional[Path]]] = {}
    if args.json_path and Path(args.json_path).exists():
        found = from_manifest(Path(args.json_path), args.variants, only=args.only)
    for pid, vars_map in rendered.items():
        if args.only == "fg" and not pid.startswith("fg-"):
            continue
        if args.only == "scenes" and pid.startswith("fg-"):
            continue
        found.setdefault(pid, {}).update({k: v for k, v in vars_map.items() if v})
        found[pid] = {
            k: found[pid].get(k) or v
            for k, v in {**{k: None for k in found.get(pid, {})}, **vars_map}.items()
        }

    if args.ids:
        wanted_ids = set(args.ids)
        found = {k: v for k, v in found.items() if k in wanted_ids}
    if args.arco:
        wanted = {str(a) for a in args.arco}
        found = {k: v for k, v in found.items() if arco_of(k) in wanted}

    total_variants = args.variants or (
        max((max(v) if v else 1) for v in found.values()) if found else 1
    )

    # --- estado -----------------------------------------------------------
    if args.status:
        renderizados = sum(1 for v in found.values() for p_item in v.values() if p_item)
        previstas = sum(len(v) for v in found.values())
        logger.info("prompts en el plan                : %d", len(found))
        logger.info("imágenes previstas (con variantes): %d", previstas)
        logger.info("imágenes renderizadas             : %d", renderizados)
        logger.info("variantes por prompt              : %d", total_variants)
        for a in ARCO_ORDER:
            ids = [k for k in found if arco_of(k) == a]
            if not ids:
                continue
            hechas = sum(1 for k in ids for p_item in found[k].values() if p_item)
            prev = sum(len(found[k]) for k in ids)
            logger.info("  arco %-3s %4d/%-4d imágenes · %3d prompts", a, hechas, prev, len(ids))
        return 0

    if not found:
        logger.warning("No hay prompts en %s ni renders en %s/.", args.json_path, renders)
        return 0

    out_dir.mkdir(parents=True, exist_ok=True)

    # --- variaciones: una hoja por prompt -----------------------------------
    if args.layout == "variations":
        index = []
        for n, (pid, vars_map) in enumerate(found.items(), 1):
            sheet = build_variations(pid, vars_map, args)
            if sheet is None:
                continue
            out = out_dir / f"var_{pid}.png"
            sheet.save(out)
            index.append({"id": pid, "sheet": str(out), "variants": sorted(vars_map)})
            logger.debug("[%d/%d] %s", n, len(found), out)
        (Path(args.index) if args.index else out_dir / "contact_sheet_index.json").write_text(
            json.dumps({"layout": "variations", "sheets": index}, indent=2, ensure_ascii=False),
            "utf-8",
        )
        logger.info("%d hojas de variaciones en %s/", len(index), out_dir)
        return 0

    # --- grid: hojas agrupadas ---------------------------------------------
    groups: Dict[str, List[Tuple[str, int, Optional[Path]]]] = defaultdict(list)
    for pid, vars_map in found.items():
        key = group_key(pid, args.group_by)
        if total_variants <= 1:
            groups[key].append((pid, 1, vars_map.get(1)))
        else:
            for k in range(1, total_variants + 1):
                groups[key].append((pid, k, vars_map.get(k)))

    order = sorted(groups, key=lambda k: (ARCO_ORDER.index(k) if k in ARCO_ORDER else 99, k))
    per_page = args.cols * args.rows
    index = []
    for key in order:
        items = groups[key]
        label = ARCO_TITLES.get(key, key)
        for page_no, start in enumerate(range(0, len(items), per_page), 1):
            chunk = items[start:start + per_page]
            sheet = build_grid(
                chunk,
                total_variants,
                args,
                out_dir,
                f"{args.title_prefix} · {label}",
                page_no,
            )
            if sheet is None:
                continue
            fname = (
                f"sheet_arco-{key}_p{page_no:02d}.png"
                if args.group_by == "arco"
                else f"sheet_{key}_p{page_no:02d}.png"
            )
            out = out_dir / fname
            sheet.save(out)
            index.append({
                "group": key,
                "title": label,
                "page": page_no,
                "sheet": str(out),
                "items": [i[0] for i in chunk],
                "variants": [i[1] for i in chunk],
            })
            logger.debug("[%s pág %d] %s (%d celdas)", key, page_no, out, len(chunk))

    (Path(args.index) if args.index else out_dir / "contact_sheet_index.json").write_text(
        json.dumps(
            {
                "layout": "grid",
                "group_by": args.group_by,
                "variants": total_variants,
                "sheets": index,
            },
            indent=2,
            ensure_ascii=False,
        ),
        "utf-8",
    )
    logger.info("%d hojas en %s/ · índice: contact_sheet_index.json", len(index), out_dir)
    return 0


if __name__ == "__main__":
    sys.exit(main())
