#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
transparency.py — Utilidades de prompts y extracción/verificación de canal alfa (RGBA)
para personajes foreground (`fg`) de novelas visuales.

Estrategia por modelo:
  * qwen (Qwen-Image-2.1-Turbo):
      Soporta salida RGBA nativa mediante el envoltorio oficial de prompt:
      "This is an RGBA image with transparency. ... The image has alpha channel
       and the background is transparent."
      Tras renderizar, se verifica que el PNG tenga transparencia real; si por
      cualquier motivo saliera opaco, se aplica fallback automático.
  * minimax (MiniMax-H3-Image):
      Su VAE es RGB de 3 canales (sin alfa nativo). El prompt aísla al sujeto
      sobre un fondo verde croma uniforme (#00FF00) sin sombras y luego se
      convierte a PNG RGBA transparente con `rembg` (si está instalado) o con
      nuestro motor integrado en Pillow (flood-fill conectado a bordes +
      supresión de contaminación verde / despill + suavizado de bordes).

Uso directo
-----------
# Verificar si una carpeta o PNG tiene transparencia real
python3 transparency.py --check renders/qwen/fg

# Convertir un PNG opaco con fondo uniforme/croma a RGBA transparente
python3 transparency.py input.png -o output.png
"""

from __future__ import annotations

import argparse
import collections
import logging
import statistics
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

logger = logging.getLogger("transparency")

try:
    from PIL import Image
except ImportError:  # pragma: no cover
    sys.exit("Se necesita Pillow: pip install pillow")


def _clean_sentence(text: str) -> str:
    return text.strip().rstrip(".")


def wrap_fg_prompt(
    description: str,
    model_key: str,
    *,
    style_suffix: str = "",
    is_symbolic: bool = False,
) -> str:
    """
    Construye un prompt optimizado para generar un sprite foreground transparente.

    Para `qwen`: usa el formato RGBA oficial de Qwen-Image-2.1.
    Para `minimax`: aísla el sujeto sobre pantalla verde croma (#00FF00) para
    extracción limpia del canal alfa en post-procesado.
    """
    desc = _clean_sentence(description)
    style = _clean_sentence(style_suffix) if style_suffix else ""

    if is_symbolic:
        framing = (
            "Visual novel foreground symbolic prop, isolated centered object, "
            "crisp clean silhouette, entire object visible with generous margin"
        )
    else:
        framing = (
            "Visual novel foreground character sprite, isolated full-body standing "
            "portrait facing slightly three-quarter toward camera, centered, "
            "full figure visible with clear silhouette and margin around head and feet"
        )

    body_parts = [framing, desc]
    if style:
        # Evitamos palabras de fondo/entorno que compitan con la transparencia
        body_parts.append(style)
    body = ". ".join(p for p in body_parts if p)

    mk = model_key.strip().lower()
    if mk in ("qwen", "qwen-turbo", "qwen-image-2.1-turbo"):
        return (
            f"This is an RGBA image with transparency. {body}. "
            "No background scenery, no floor, no frame. "
            "The image has alpha channel and the background is transparent."
        )

    # MiniMax-H3-Image (RGB -> chroma-key + despill / rembg)
    return (
        f"{body}. "
        "Subject cleanly isolated on a completely flat, solid, uniform pure bright "
        "chroma-key green screen background (#00FF00), zero scenery, no props on floor, "
        "no cast shadow on the backdrop, neutral rim lighting with no green spill on "
        "clothes or skin, crisp edges around the silhouette."
    )


def inspect_alpha(img: Image.Image) -> Dict[str, Any]:
    """Inspecciona si una imagen PIL posee un canal alfa con transparencia real."""
    w, h = img.size
    bands = img.getbands()
    has_alpha_band = "A" in bands
    if not has_alpha_band or w == 0 or h == 0:
        return {
            "mode": img.mode,
            "has_alpha_band": False,
            "transparent_ratio": 0.0,
            "opaque_ratio": 1.0,
            "border_transparent_ratio": 0.0,
            "has_real_transparency": False,
        }

    alpha = img.getchannel("A")
    alpha_bytes = alpha.tobytes()
    total = w * h

    # Muestreo exacto sobre todos los píxeles usando histograma (en C, instantáneo)
    hist = alpha.histogram()
    transparent_px = sum(hist[:16])       # alpha 0..15
    opaque_px = sum(hist[240:])           # alpha 240..255

    # Revisar los 4 bordes exteriores
    border_total = 0
    border_trans = 0
    # Fila superior e inferior
    top_off = 0
    bot_off = (h - 1) * w
    for x in range(w):
        border_total += 2
        if alpha_bytes[top_off + x] < 128:
            border_trans += 1
        if alpha_bytes[bot_off + x] < 128:
            border_trans += 1
    # Columna izquierda y derecha
    for y in range(1, h - 1):
        row_off = y * w
        border_total += 2
        if alpha_bytes[row_off] < 128:
            border_trans += 1
        if alpha_bytes[row_off + w - 1] < 128:
            border_trans += 1

    trans_ratio = transparent_px / total
    opaque_ratio = opaque_px / total
    border_ratio = border_trans / max(1, border_total)

    has_real = (trans_ratio >= 0.05) and (border_ratio >= 0.35) and (opaque_ratio >= 0.02)
    return {
        "mode": img.mode,
        "has_alpha_band": True,
        "transparent_ratio": round(trans_ratio, 4),
        "opaque_ratio": round(opaque_ratio, 4),
        "border_transparent_ratio": round(border_ratio, 4),
        "has_real_transparency": has_real,
    }


def _try_rembg(img: Image.Image) -> Optional[Image.Image]:
    """Intenta segmentar con `rembg` si está instalado en el entorno."""
    try:
        from rembg import remove  # type: ignore
    except ImportError:
        return None
    try:
        out = remove(img.convert("RGBA"))
        if isinstance(out, Image.Image):
            return out.convert("RGBA")
    except Exception:
        return None
    return None


def _is_green_chroma(r: int, g: int, b: int) -> bool:
    return g >= 85 and (g - (r if r > b else b)) >= 24


def remove_background_chromakey_floodfill(
    img: Image.Image,
    *,
    color_tolerance: int = 44,
    feather_band: int = 24,
) -> Tuple[Image.Image, str]:
    """
    Convierte una imagen opaca en RGBA transparente usando únicamente Pillow + stdlib:
      1. Analiza los 4 bordes para detectar si hay pantalla verde croma (#00FF00)
         o un fondo uniforme alternativo (blanco/gris/oscuro).
      2. Ejecuta flood-fill 4-conectado desde el perímetro para eliminar solo el
         fondo exterior (sin perforar ojos, telas ni detalles interiores).
      3. Suaviza los píxeles de frontera (anti-aliasing de 2 píxeles) y aplica
         despill de verde si el fondo era croma verde.
    """
    rgba = img.convert("RGBA")
    w, h = rgba.size
    n = w * h
    data = bytearray(rgba.tobytes())

    # 1. Muestrear el perímetro completo
    border_indices: List[int] = []
    border_r: List[int] = []
    border_g: List[int] = []
    border_b: List[int] = []
    green_votes = 0

    def _add_border(idx: int) -> None:
        nonlocal green_votes
        border_indices.append(idx)
        off = idx * 4
        r, g, b = data[off], data[off + 1], data[off + 2]
        border_r.append(r)
        border_g.append(g)
        border_b.append(b)
        if _is_green_chroma(r, g, b):
            green_votes += 1

    for x in range(w):
        _add_border(x)
        if h > 1:
            _add_border((h - 1) * w + x)
    for y in range(1, h - 1):
        _add_border(y * w)
        if w > 1:
            _add_border(y * w + (w - 1))

    green_ratio = green_votes / max(1, len(border_indices))
    use_green_mode = green_ratio >= 0.45

    if use_green_mode:
        # Mediana solo de los píxeles verdes del borde
        gr = [r for r, g, b in zip(border_r, border_g, border_b) if _is_green_chroma(r, g, b)]
        gg = [g for r, g, b in zip(border_r, border_g, border_b) if _is_green_chroma(r, g, b)]
        gb = [b for r, g, b in zip(border_r, border_g, border_b) if _is_green_chroma(r, g, b)]
        bg_r = int(statistics.median(gr)) if gr else 0
        bg_g = int(statistics.median(gg)) if gg else 255
        bg_b = int(statistics.median(gb)) if gb else 0
        tol_sq = (color_tolerance + 26) ** 2
        method = "chromakey-green-floodfill"
    else:
        bg_r = int(statistics.median(border_r)) if border_r else 255
        bg_g = int(statistics.median(border_g)) if border_g else 255
        bg_b = int(statistics.median(border_b)) if border_b else 255
        # Ajustar tolerancia a la variación natural del fondo en bordes
        diffs = [
            abs(r - bg_r) + abs(g - bg_g) + abs(b - bg_b)
            for r, g, b in zip(border_r, border_g, border_b)
        ]
        mad = int(statistics.median(diffs)) if diffs else 0
        eff_tol = max(color_tolerance, min(95, mad * 2 + 24))
        tol_sq = eff_tol * eff_tol
        method = "border-floodfill"

    # 2. Flood-fill 4-conectado desde el perímetro
    # mask: 0 = sujeto, 1 = fondo confirmado
    mask = bytearray(n)
    queue: collections.deque[int] = collections.deque()

    for idx in border_indices:
        if mask[idx]:
            continue
        off = idx * 4
        r, g, b = data[off], data[off + 1], data[off + 2]
        if use_green_mode:
            is_bg = (
                (g >= 75 and (g - (r if r > b else b)) >= 20)
                or ((r - bg_r) ** 2 + (g - bg_g) ** 2 + (b - bg_b) ** 2) <= tol_sq
            )
        else:
            is_bg = ((r - bg_r) ** 2 + (g - bg_g) ** 2 + (b - bg_b) ** 2) <= tol_sq
        if is_bg:
            mask[idx] = 1
            queue.append(idx)

    # BFS sobre la grilla
    while queue:
        idx = queue.popleft()
        x = idx % w
        y = idx // w

        # Vecinos 4-conectados
        if x > 0:
            nb = idx - 1
            if not mask[nb]:
                off = nb * 4
                r, g, b = data[off], data[off + 1], data[off + 2]
                if use_green_mode:
                    ok = (
                        (g >= 72 and (g - (r if r > b else b)) >= 18)
                        or ((r - bg_r) ** 2 + (g - bg_g) ** 2 + (b - bg_b) ** 2) <= tol_sq
                    )
                else:
                    ok = ((r - bg_r) ** 2 + (g - bg_g) ** 2 + (b - bg_b) ** 2) <= tol_sq
                if ok:
                    mask[nb] = 1
                    queue.append(nb)
        if x + 1 < w:
            nb = idx + 1
            if not mask[nb]:
                off = nb * 4
                r, g, b = data[off], data[off + 1], data[off + 2]
                if use_green_mode:
                    ok = (
                        (g >= 72 and (g - (r if r > b else b)) >= 18)
                        or ((r - bg_r) ** 2 + (g - bg_g) ** 2 + (b - bg_b) ** 2) <= tol_sq
                    )
                else:
                    ok = ((r - bg_r) ** 2 + (g - bg_g) ** 2 + (b - bg_b) ** 2) <= tol_sq
                if ok:
                    mask[nb] = 1
                    queue.append(nb)
        if y > 0:
            nb = idx - w
            if not mask[nb]:
                off = nb * 4
                r, g, b = data[off], data[off + 1], data[off + 2]
                if use_green_mode:
                    ok = (
                        (g >= 72 and (g - (r if r > b else b)) >= 18)
                        or ((r - bg_r) ** 2 + (g - bg_g) ** 2 + (b - bg_b) ** 2) <= tol_sq
                    )
                else:
                    ok = ((r - bg_r) ** 2 + (g - bg_g) ** 2 + (b - bg_b) ** 2) <= tol_sq
                if ok:
                    mask[nb] = 1
                    queue.append(nb)
        if y + 1 < h:
            nb = idx + w
            if not mask[nb]:
                off = nb * 4
                r, g, b = data[off], data[off + 1], data[off + 2]
                if use_green_mode:
                    ok = (
                        (g >= 72 and (g - (r if r > b else b)) >= 18)
                        or ((r - bg_r) ** 2 + (g - bg_g) ** 2 + (b - bg_b) ** 2) <= tol_sq
                    )
                else:
                    ok = ((r - bg_r) ** 2 + (g - bg_g) ** 2 + (b - bg_b) ** 2) <= tol_sq
                if ok:
                    mask[nb] = 1
                    queue.append(nb)

    # 3. Aplicar alfa 0 al fondo confirmado y recolectar banda de contorno (2 px)
    edge_ring_1: List[int] = []
    for idx in range(n):
        if mask[idx]:
            data[idx * 4 + 3] = 0
        else:
            x = idx % w
            y = idx // w
            if (
                (x > 0 and mask[idx - 1])
                or (x + 1 < w and mask[idx + 1])
                or (y > 0 and mask[idx - w])
                or (y + 1 < h and mask[idx + w])
            ):
                edge_ring_1.append(idx)

    # Segundo anillo de 1 px para despill suave
    edge_ring_2: List[int] = []
    seen_edge = set(edge_ring_1)
    for idx in edge_ring_1:
        x = idx % w
        y = idx // w
        for nb in (
            idx - 1 if x > 0 else -1,
            idx + 1 if x + 1 < w else -1,
            idx - w if y > 0 else -1,
            idx + w if y + 1 < h else -1,
        ):
            if nb >= 0 and not mask[nb] and nb not in seen_edge:
                seen_edge.add(nb)
                edge_ring_2.append(nb)

    # 4. Suavizado de alfa + despill de verde en el borde
    soft_span = max(1, feather_band)
    for ring_level, ring in ((1, edge_ring_1), (2, edge_ring_2)):
        for idx in ring:
            off = idx * 4
            r, g, b = data[off], data[off + 1], data[off + 2]
            if use_green_mode:
                dom = g - (r if r > b else b)
                if dom > 0:
                    # Suprimir halo verde preservando luminosidad
                    cap = (r + b) // 2 + (6 if ring_level == 1 else 14)
                    if g > cap:
                        data[off + 1] = cap
                    if ring_level == 1:
                        # Cuanto más verde era el borde, más semitransparente queda
                        alpha_val = max(0, min(255, int(255 * (1.0 - dom / float(soft_span + 18)))))
                        data[off + 3] = alpha_val
            elif ring_level == 1:
                dist = ((r - bg_r) ** 2 + (g - bg_g) ** 2 + (b - bg_b) ** 2) ** 0.5
                base_tol = tol_sq ** 0.5
                if dist < base_tol + soft_span:
                    t = max(0.0, min(1.0, (dist - base_tol * 0.85) / float(soft_span + 12)))
                    data[off + 3] = int(255 * t)

    out = Image.frombytes("RGBA", (w, h), bytes(data))
    return out, method


def ensure_transparent_png(
    path: Path,
    model_key: str,
    *,
    backend: str = "auto",
    keep_raw: bool = False,
) -> Dict[str, Any]:
    """
    Garantiza que `path` sea un PNG RGBA con fondo transparente real.
    Devuelve un dict de metadatos para registrar en `<id>.json`.
    """
    path = Path(path)
    with Image.open(path) as opened:
        img = opened.copy()

    before = inspect_alpha(img)
    if before["has_real_transparency"]:
        # Ya viene con canal alfa nativo (p. ej. Qwen-Image-2.1-Turbo)
        if img.mode != "RGBA":
            tmp = path.with_suffix(".rgba.tmp.png")
            img.convert("RGBA").save(tmp, format="PNG")
            tmp.replace(path)
        return {
            "transparent": True,
            "alpha_method": "native-rgba",
            "verified_rgba": True,
            **before,
        }

    if keep_raw:
        raw_path = path.with_name(f"{path.stem}.raw.png")
        img.save(raw_path, format="PNG")

    result_img: Optional[Image.Image] = None
    method = ""

    if backend in ("auto", "rembg"):
        rembg_img = _try_rembg(img)
        if rembg_img is not None:
            info = inspect_alpha(rembg_img)
            if info["has_real_transparency"]:
                result_img = rembg_img
                method = "rembg"

    if result_img is None:
        if backend == "rembg":
            raise RuntimeError(
                "Se pidió --alpha-backend rembg pero `rembg` no está instalado "
                "(instala `pip install rembg onnxruntime` o usa `--alpha-backend auto`)."
            )
        result_img, method = remove_background_chromakey_floodfill(img)

    tmp = path.with_suffix(".rgba.tmp.png")
    result_img.save(tmp, format="PNG")
    tmp.replace(path)

    after = inspect_alpha(result_img)
    logger.debug(
        "RGBA aplicado en %s (model=%s, method=%s, trans=%.1f%%, border=%.1f%%)",
        path,
        model_key,
        method,
        after["transparent_ratio"] * 100.0,
        after["border_transparent_ratio"] * 100.0,
    )
    return {
        "transparent": True,
        "alpha_method": method,
        "model_key": model_key,
        "verified_rgba": bool(after["has_real_transparency"]),
        **after,
    }


def main(argv: Optional[List[str]] = None) -> int:
    p = argparse.ArgumentParser(
        description="Verifica o convierte sprites FG a PNG RGBA transparente.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    p.add_argument("target", help="ruta a un PNG o carpeta")
    p.add_argument("-o", "--output", default=None, help="ruta de salida (si es un solo PNG)")
    p.add_argument("--check", action="store_true", help="solo inspeccionar transparencia sin modificar")
    p.add_argument("--backend", choices=["auto", "rembg", "chromakey"], default="auto")
    p.add_argument("--keep-raw", action="store_true", help="guardar copia .raw.png antes de quitar fondo")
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

    target = Path(args.target)
    files = sorted(target.rglob("*.png")) if target.is_dir() else [target]
    files = [f for f in files if not f.name.endswith((".tmp.png", ".raw.png"))]

    if not files:
        logger.error("No se encontraron PNG en %s", target)
        return 1

    bad = 0
    for f in files:
        if args.check:
            with Image.open(f) as im:
                info = inspect_alpha(im)
            ok = info["has_real_transparency"]
            if not ok:
                bad += 1
            logger.info(
                "%s %s  mode=%s trans=%.1f%% border=%.1f%%",
                "OK   " if ok else "OPACO",
                f,
                info["mode"],
                info["transparent_ratio"] * 100.0,
                info["border_transparent_ratio"] * 100.0,
            )
        else:
            dest = Path(args.output) if (args.output and len(files) == 1) else f
            if dest != f:
                dest.parent.mkdir(parents=True, exist_ok=True)
                Image.open(f).save(dest, format="PNG")
            res = ensure_transparent_png(dest, "manual", backend=args.backend, keep_raw=args.keep_raw)
            logger.info(
                "%s %s  method=%s trans=%.1f%%",
                "OK   " if res["verified_rgba"] else "AVISO",
                dest,
                res["alpha_method"],
                res["transparent_ratio"] * 100.0,
            )
    return 1 if (args.check and bad > 0) else 0


if __name__ == "__main__":
    sys.exit(main())
