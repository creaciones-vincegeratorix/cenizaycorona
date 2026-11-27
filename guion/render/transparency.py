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
      Su VAE es RGB de 3 canales (sin alfa nativo) y corre con CFG=1.0 sin
      negative prompt. Para evitar halos verdes, bolsas verdes encerradas entre
      brazos/armas/dedos y ringing magenta del VAE en bordes:
        1. Prompting agresivo exclusivo de MiniMax: antepone y refuerza el
           aislamiento en estudio sobre croma mate #00FF00 (front-loading +
           sandwich), elimina palabras detonantes de halo ("rim lighting",
           "green spill", "haze") y especifica iluminación frontal desacoplada
           con contornos nítidos y huecos interiores llenos de #00FF00.
        2. Pipeline de chroma-key y matting basado en estándares VFX e
           investigación (Pillow + stdlib, sin dependencias externas extra):
             - Muestreo adaptativo del telón en RGB e ITU-R BT.709 YCbCr.
             - Diferencia de color Vlahos/Ultimatte (Smith & Blinn, SIGGRAPH 1996)
               + distancia cromática BT.709 (invariante a sombras verdes).
             - Flood-fill exterior + detección y vaciado de huecos interiores
               encerrados de croma verde (entre dedos, armas, brazos).
             - Trimap + matte continuo con Clip Black/White y Matte Choke
               (Keylight / Primatte / Fusion Delta Keyer) protegiendo puntas finas.
             - Refinamiento preservador de bordes mediante Guided Filter
               (He, Sun & Tang, ECCV 2010 / IEEE TPAMI 2013).
             - Despill multi-zona con preservación de luminancia Rec.709 y
               supresión de ringing magenta opuesto del VAE en bordes.
             - Descontaminación de color de primer plano por convolución
               normalizada multi-escala (Nuke EdgeExtend / Germer et al. 2020)
               para que cada píxel semitransparente herede el color limpio
               del interior del personaje y nunca el verde del fondo.

Uso directo
-----------
# Verificar si una carpeta o PNG tiene transparencia real
python3 transparency.py --check renders/qwen/fg

# Convertir un PNG opaco con fondo uniforme/croma a RGBA transparente
python3 transparency.py input.png -o output.png

# Relimpiar sprites FG de MiniMax ya procesados (elimina halos y huecos verdes)
python3 transparency.py --reclean --model minimax renders/minimax/fg
"""

from __future__ import annotations

import argparse
import collections
import logging
import math
import re
import statistics
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

logger = logging.getLogger("transparency")

try:
    from PIL import Image, ImageChops, ImageFilter, ImageMath
except ImportError:  # pragma: no cover
    sys.exit("Se necesita Pillow: pip install pillow")


MINIMAX_MODEL_KEYS = frozenset({"minimax", "minimax-h3", "minimax-h3-image"})
QWEN_MODEL_KEYS = frozenset({"qwen", "qwen-turbo", "qwen-image-2.1-turbo"})


def is_minimax_model(model_key: str) -> bool:
    return (model_key or "").strip().lower() in MINIMAX_MODEL_KEYS


def is_qwen_model(model_key: str) -> bool:
    return (model_key or "").strip().lower() in QWEN_MODEL_KEYS


def _clean_sentence(text: str) -> str:
    return text.strip().rstrip(".")


def _adapt_style_for_minimax_chroma(style: str) -> str:
    """
    Ajusta únicamente para sprites FG de MiniMax las cláusulas de estilo que
    suelen difuminar o contaminar el borde contra el telón #00FF00 (p. ej.
    pincelada suelta en silueta o neblina atmosférica), manteniendo intacto el
    estilo pictórico en el interior de la figura.
    """
    if not style:
        return ""
    s = style
    # Conservar la textura pictórica en el interior pero exigir contorno nítido
    s = re.sub(
        r"\bpainterly visible brushwork\b",
        "crisp painterly brushwork confined strictly inside the figure with a clean solid outer contour",
        s,
        flags=re.IGNORECASE,
    )
    # Quitar neblina/haze que mezcla verde del fondo en el borde
    s = re.sub(r",?\s*\batmospheric haze\b", "", s, flags=re.IGNORECASE)
    s = re.sub(r"\s{2,}", " ", s).strip(" ,.")
    return s


def wrap_fg_prompt(
    description: str,
    model_key: str,
    *,
    style_suffix: str = "",
    is_symbolic: bool = False,
) -> str:
    """
    Construye un prompt optimizado para generar un sprite foreground transparente.

    - `qwen`: usa el formato RGBA oficial de Qwen-Image-2.1 (sin cambios).
    - `minimax`: aplica prompting agresivo de estudio chroma-key #00FF00
      exclusivo para MiniMax-H3-Image (CFG=1.0, sin negative prompt):
      front-loading + sandwich reinforcement, iluminación frontal desacoplada
      del fondo, silueta opaca y nítida, y huecos interiores llenos de #00FF00.
    - Otros modelos RGB (p. ej. `nanobanana`): aislamiento chroma estándar.
    """
    desc = _clean_sentence(description)
    style = _clean_sentence(style_suffix) if style_suffix else ""

    if is_qwen_model(model_key):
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
            body_parts.append(style)
        body = ". ".join(p for p in body_parts if p)
        return (
            f"This is an RGBA image with transparency. {body}. "
            "No background scenery, no floor, no frame. "
            "The image has alpha channel and the background is transparent."
        )

    if is_minimax_model(model_key):
        # Estrategia agresiva exclusiva para MiniMax-H3-Image (CFG=1.0, sin negative prompt):
        # 1. Front-loading del fondo #00FF00 para máxima atención del text encoder Qwen3-VL-32B.
        # 2. Física de iluminación de estudio estrictamente positiva (evita palabras detonantes
        #    como "rim lighting" o "green spill" que inducen halos verdes/magenta en difusión).
        # 3. Refuerzo explícito de contorno opaco nítido y de #00FF00 en huecos cerrados
        #    (entre brazos, dedos, piernas, cabello y armas/objetos).
        mm_style = _adapt_style_for_minimax_chroma(style)
        if is_symbolic:
            prefix = (
                "Studio chroma-key cutout object on a completely flat, solid, unlit matte "
                "pure chroma-key green screen background (#00FF00). "
                "Visual novel foreground symbolic prop, isolated centered object, "
                "entire object fully visible with generous uniform #00FF00 green margin on all sides "
                "and a razor-sharp opaque outer silhouette"
            )
        else:
            prefix = (
                "Studio chroma-key cutout sprite on a completely flat, solid, unlit matte "
                "pure chroma-key green screen background (#00FF00). "
                "Visual novel foreground character sprite, isolated full-body standing portrait "
                "facing slightly three-quarter toward camera, centered, entire figure fully visible "
                "from head to feet with generous uniform #00FF00 green margin on all sides "
                "and a razor-sharp opaque outer silhouette"
            )

        body_parts = [prefix, desc]
        if mm_style:
            body_parts.append(mm_style)
        body = ". ".join(p for p in body_parts if p)

        return (
            f"{body}. "
            "Front-keyed studio lighting isolated exclusively on the subject and completely "
            "decoupled from the backdrop; outer edges of hair, skin, garments, hands, and props "
            "remain solid, opaque, sharply cut, and pure in their true material colours. "
            "Completely flat, uniform, shadowless pure #00FF00 green fills the entire backdrop "
            "and every enclosed gap between arms, fingers, legs, hair strands, and held items, "
            "with zero scenery, zero ground plane, zero cast shadows, zero haze, zero glow, "
            "and zero colour bleed at the contour."
        )

    # Otros modelos RGB (p. ej. Nano Banana)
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
        body_parts.append(style)
    body = ". ".join(p for p in body_parts if p)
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
    top_off = 0
    bot_off = (h - 1) * w
    for x in range(w):
        border_total += 2
        if alpha_bytes[top_off + x] < 128:
            border_trans += 1
        if alpha_bytes[bot_off + x] < 128:
            border_trans += 1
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


# --------------------------------------------------------------------------- #
# Primitivas matemáticas VFX e investigación (BT.709, Vlahos, Guided Filter,
# Nuke EdgeExtend / Convolución Normalizada Multi-Escala)
# --------------------------------------------------------------------------- #

def _is_green_chroma(r: int, g: int, b: int) -> bool:
    return g >= 75 and (g - (r if r > b else b)) >= 22


def _rgb_to_cbcr_bt709(r: float, g: float, b: float) -> Tuple[float, float]:
    """Componentes cromáticos (Cb, Cr) según ITU-R BT.709 (invariantes a luminancia)."""
    cb = -0.114572 * r - 0.385428 * g + 0.500000 * b
    cr = 0.500000 * r - 0.454153 * g - 0.045847 * b
    return cb, cr


def _guided_filter_alpha(
    guide_l: Image.Image,
    matte_l: Image.Image,
    *,
    radius: int = 3,
    eps: float = 0.008,
) -> Image.Image:
    """
    Fast Guided Image Filter (He, Sun & Tang, ECCV 2010 / IEEE TPAMI 2013)
    ejecutado en C con Pillow (`BoxBlur` + `ImageMath`) sobre canal alfa [0..255].
    Alinea suavemente la transición alfa a los contornos reales de la imagen guía
    (cabello, ropa, manos, espadas) eliminando dientes de sierra.
    """
    # Normalizar a [0, 1] en float32 para calcular productos/varianzas con precisión
    I_f = ImageMath.lambda_eval(lambda d: d["i"] / 255.0, i=guide_l.convert("F"))
    p_f = ImageMath.lambda_eval(lambda d: d["p"] / 255.0, p=matte_l.convert("F"))

    # BoxBlur en Pillow opera sobre L (C optimizado): cuantizamos productos a [0..255]
    # y devolvemos a float [0..1] para las ecuaciones exactas de a y b.
    box = ImageFilter.BoxBlur(radius)

    II_l = ImageMath.lambda_eval(lambda d: d["i"] * d["i"] * 255.0, i=I_f).convert("L")
    Ip_l = ImageMath.lambda_eval(lambda d: d["i"] * d["p"] * 255.0, i=I_f, p=p_f).convert("L")

    mean_I = ImageMath.lambda_eval(lambda d: d["x"] / 255.0, x=guide_l.filter(box).convert("F"))
    mean_p = ImageMath.lambda_eval(lambda d: d["x"] / 255.0, x=matte_l.filter(box).convert("F"))
    corr_II = ImageMath.lambda_eval(lambda d: d["x"] / 255.0, x=II_l.filter(box).convert("F"))
    corr_Ip = ImageMath.lambda_eval(lambda d: d["x"] / 255.0, x=Ip_l.filter(box).convert("F"))

    # var_I = corr_II - mean_I^2, cov_Ip = corr_Ip - mean_I * mean_p
    a_f = ImageMath.lambda_eval(
        lambda d: (d["c_ip"] - d["m_i"] * d["m_p"])
        / (d["max"](d["c_ii"] - d["m_i"] * d["m_i"], 0.0) + d["eps"]),
        c_ip=corr_Ip,
        c_ii=corr_II,
        m_i=mean_I,
        m_p=mean_p,
        eps=float(eps),
    )
    b_f = ImageMath.lambda_eval(
        lambda d: d["m_p"] - d["a"] * d["m_i"],
        m_p=mean_p,
        a=a_f,
        m_i=mean_I,
    )

    # Suavizar a y b en rango acotado [-4..4] mapeado a [0..255] para usar BoxBlur en C
    def _blur_signed(img_f: Image.Image, bound: float = 4.0) -> Image.Image:
        inv_2b = 255.0 / (2.0 * bound)
        enc = ImageMath.lambda_eval(
            lambda d: d["min"](d["max"]((d["x"] + d["b"]) * d["s"], 0.0), 255.0),
            x=img_f,
            b=bound,
            s=inv_2b,
        ).convert("L")
        blurred = enc.filter(box).convert("F")
        return ImageMath.lambda_eval(
            lambda d: (d["x"] / d["s"]) - d["b"],
            x=blurred,
            b=bound,
            s=inv_2b,
        )

    mean_a = _blur_signed(a_f, 4.0)
    mean_b = _blur_signed(b_f, 4.0)

    q_l = ImageMath.lambda_eval(
        lambda d: d["min"](d["max"]((d["ma"] * d["i"] + d["mb"]) * 255.0, 0.0), 255.0),
        ma=mean_a,
        mb=mean_b,
        i=I_f,
    ).convert("L")
    return q_l


def _edge_extend_rgb(
    rgb_img: Image.Image,
    core_mask: Image.Image,
    radii: Tuple[float, ...] = (2.0, 5.0, 12.0),
) -> Tuple[bytes, bytes]:
    """
    Nuke `EdgeExtend` / Convolución Normalizada Multi-Escala (Germer et al. 2020):
    Extiende hacia afuera el color limpio del interior confirmado (`core_mask`)
    sin mezclar píxeles del fondo ni del halo contaminado:
        ext_C(r) = GaussianBlur(C * M, r) / GaussianBlur(M, r)
    Combina múltiples escalas (de fina a gruesa) para preservar detalles finos
    (cuernos, dedos, hojas de espada) y a la vez cubrir zonas más anchas.

    Devuelve `(ext_rgb_bytes, support_bytes)` donde `support > 0` indica que el
    píxel tiene soporte válido de primer plano limpio.
    """
    w, h = rgb_img.size
    r_ch, g_ch, b_ch = rgb_img.split()
    rm = ImageChops.multiply(r_ch, core_mask)
    gm = ImageChops.multiply(g_ch, core_mask)
    bm = ImageChops.multiply(b_ch, core_mask)

    one_img = Image.new("L", (w, h), 1)

    scale_rgbs: List[bytes] = []
    scale_masks: List[bytes] = []

    for rad in radii:
        gb = ImageFilter.GaussianBlur(rad)
        m_b = core_mask.filter(gb)
        den = ImageChops.lighter(m_b, one_img).convert("F")

        er = ImageMath.lambda_eval(
            lambda d: d["min"](d["max"](d["num"] * 255.0 / d["den"], 0.0), 255.0),
            num=rm.filter(gb).convert("F"),
            den=den,
        ).convert("L")
        eg = ImageMath.lambda_eval(
            lambda d: d["min"](d["max"](d["num"] * 255.0 / d["den"], 0.0), 255.0),
            num=gm.filter(gb).convert("F"),
            den=den,
        ).convert("L")
        eb = ImageMath.lambda_eval(
            lambda d: d["min"](d["max"](d["num"] * 255.0 / d["den"], 0.0), 255.0),
            num=bm.filter(gb).convert("F"),
            den=den,
        ).convert("L")

        scale_rgbs.append(Image.merge("RGB", (er, eg, eb)).tobytes())
        scale_masks.append(m_b.tobytes())

    # Mezclar de la escala más fina a la más gruesa donde haya soporte real (>= 8/255)
    n = w * h
    out_rgb = bytearray(scale_rgbs[-1])
    out_sup = bytearray(scale_masks[-1])

    # Recorrer desde penúltima hasta la más fina sobrescribiendo donde haya buen soporte
    for s_idx in range(len(radii) - 2, -1, -1):
        s_rgb = scale_rgbs[s_idx]
        s_m = scale_masks[s_idx]
        for i in range(n):
            mv = s_m[i]
            if mv >= 24:
                off = i * 3
                out_rgb[off] = s_rgb[off]
                out_rgb[off + 1] = s_rgb[off + 1]
                out_rgb[off + 2] = s_rgb[off + 2]
                if mv > out_sup[i]:
                    out_sup[i] = mv
            elif mv >= 6:
                t = (mv - 6) / 18.0
                inv_t = 1.0 - t
                off = i * 3
                out_rgb[off] = int(s_rgb[off] * t + out_rgb[off] * inv_t)
                out_rgb[off + 1] = int(s_rgb[off + 1] * t + out_rgb[off + 1] * inv_t)
                out_rgb[off + 2] = int(s_rgb[off + 2] * t + out_rgb[off + 2] * inv_t)
                if mv > out_sup[i]:
                    out_sup[i] = mv

    return bytes(out_rgb), bytes(out_sup)


def _despill_green_pixel(
    r: int,
    g: int,
    b: int,
    *,
    avg_weight: float,
    luma_restore: float,
    margin: float = 0.0,
) -> Tuple[int, int, int, float]:
    """
    Supresión de contaminación verde con preservación de luminancia Rec.709
    (estándar Nuke Keylight / Fusion Delta Keyer / Ultimatte):
      - `avg_weight` en [0, 1]: 0 = límite conservador `max(R, B)`,
        1 = límite agresivo `(R + B) / 2` (usado en bordes y zonas de halo).
      - `luma_restore`: fracción de luminancia Rec.709 recuperada de forma
        neutra sin introducir dominante magenta ni oscurecimiento del borde.
    Devuelve `(r_out, g_out, b_out, spill_amount)`.
    """
    mx = r if r > b else b
    avg = 0.5 * (r + b)
    limit = (1.0 - avg_weight) * mx + avg_weight * avg + margin
    if g <= limit:
        return r, g, b, 0.0

    spill = g - limit
    ng = limit

    # Restauración controlada de luminancia Rec.709 (0.2126 R + 0.7152 G + 0.0722 B)
    # Solo restauramos de manera equilibrada hacia R, G, B si no genera tono púrpura
    if luma_restore > 0.0:
        # Factor suave para evitar saturar sombras oscuras ni crear halo brillante
        boost = spill * 0.7152 * luma_restore
        # Repartir en luminancia neutra proporcionalmente (sin subir R+B por encima de G si era gris)
        nr = min(255.0, r + boost * 0.50)
        nb = min(255.0, b + boost * 0.40)
        # Mantener ng por debajo del nuevo límite para que nunca reaparezca verde
        new_mx = nr if nr > nb else nb
        new_avg = 0.5 * (nr + nb)
        new_lim = (1.0 - avg_weight) * new_mx + avg_weight * new_avg + margin
        ng = min(new_lim, ng + boost * 0.35)
        return int(nr + 0.5), int(max(0.0, min(255.0, ng)) + 0.5), int(nb + 0.5), spill

    return r, int(max(0.0, min(255.0, ng)) + 0.5), b, spill


def remove_background_chromakey_vfx(
    img: Image.Image,
    *,
    aggressive: bool = True,
    force_green: bool = False,
    reclean_existing: bool = False,
    color_tolerance: int = 44,
    feather_band: int = 24,
) -> Tuple[Image.Image, str]:
    """
    Motor de extracción chroma-key y matting de calidad VFX (Pillow + stdlib):
      1. Muestreo de borde en RGB e ITU-R BT.709 YCbCr (soporta también
         re-limpieza de PNG RGBA ya recortados con restos/huecos verdes).
      2. Flood-fill exterior + detección y vaciado de huecos interiores cerrados
         de croma verde (entre dedos, brazos, armas y cabello).
      3. Transformada de distancia multi-anillo + trimap continuo Vlahos/Keylight
         + Matte Choke (contracción sub-píxel que protege puntas delgadas).
      4. Refinamiento alfa preservador de bordes mediante Guided Filter
         (He, Sun & Tang, TPAMI 2013).
      5. Despill verde multi-zona (borde agresivo + interior conservador) con
         preservación de luminancia Rec.709 y limpieza de ringing magenta VAE.
      6. Descontaminación de color de primer plano por convolución normalizada
         multi-escala (Nuke EdgeExtend / Germer et al. 2020).
    """
    rgba = img.convert("RGBA")
    w, h = rgba.size
    n = w * h
    if n == 0:
        return rgba, "empty"

    data = bytearray(rgba.tobytes())

    # 1. Muestrear el perímetro completo y transparencia preexistente
    border_indices: List[int] = []
    border_r: List[int] = []
    border_g: List[int] = []
    border_b: List[int] = []
    green_votes = 0
    trans_border_votes = 0

    def _add_border(idx: int) -> None:
        nonlocal green_votes, trans_border_votes
        border_indices.append(idx)
        off = idx * 4
        r, g, b, a = data[off], data[off + 1], data[off + 2], data[off + 3]
        if a < 16:
            trans_border_votes += 1
            return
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

    opaque_border_cnt = max(1, len(border_r))
    green_ratio = green_votes / opaque_border_cnt
    already_keyed = reclean_existing and (trans_border_votes / max(1, len(border_indices)) >= 0.35)
    use_green_mode = force_green or (green_ratio >= 0.35) or (already_keyed and force_green)

    # Si estamos relimpiando un RGBA ya recortado sin `force_green`, detectar si tiene
    # residuos/huecos de croma verde en el interior o borde
    if already_keyed and not use_green_mode:
        green_hits = 0
        for i in range(0, n, 4):
            off = i * 4
            if data[off + 3] >= 32:
                r, g, b = data[off], data[off + 1], data[off + 2]
                if g >= 75 and (g - (r if r > b else b)) >= 28:
                    green_hits += 1
                    if green_hits >= 12:
                        use_green_mode = True
                        break

    if use_green_mode:
        gr = [r for r, g, b in zip(border_r, border_g, border_b) if _is_green_chroma(r, g, b)]
        gg = [g for r, g, b in zip(border_r, border_g, border_b) if _is_green_chroma(r, g, b)]
        gb = [b for r, g, b in zip(border_r, border_g, border_b) if _is_green_chroma(r, g, b)]
        bg_r = int(statistics.median(gr)) if gr else 0
        bg_g = int(statistics.median(gg)) if gg else 255
        bg_b = int(statistics.median(gb)) if gb else 0
        bg_cb, bg_cr = _rgb_to_cbcr_bt709(bg_r, bg_g, bg_b)
        tol_sq = (color_tolerance + (36 if aggressive else 26)) ** 2
        method = "chromakey-vfx-aggressive" if aggressive else "chromakey-vfx-standard"
    else:
        bg_r = int(statistics.median(border_r)) if border_r else 255
        bg_g = int(statistics.median(border_g)) if border_g else 255
        bg_b = int(statistics.median(border_b)) if border_b else 255
        bg_cb, bg_cr = _rgb_to_cbcr_bt709(bg_r, bg_g, bg_b)
        diffs = [
            abs(r - bg_r) + abs(g - bg_g) + abs(b - bg_b)
            for r, g, b in zip(border_r, border_g, border_b)
        ]
        mad = int(statistics.median(diffs)) if diffs else 0
        eff_tol = max(color_tolerance, min(95, mad * 2 + 24))
        tol_sq = eff_tol * eff_tol
        method = "border-floodfill-vfx"

    # Predicado dual (Vlahos color-difference + BT.709 YCbCr + RGB) para píxel de fondo
    if use_green_mode:
        if aggressive:
            ycbcr_dist_sq_limit = 64.0 * 64.0

            def _is_bg_pixel(r: int, g: int, b: int) -> bool:
                mx = r if r > b else b
                d_max = g - mx
                if d_max >= 12 and g >= 48:
                    return True
                # Sombras verdes oscuras en bordes (invariante a brillo)
                if d_max >= 8 and g >= 28 and (d_max * 100 >= g * 24):
                    return True
                if d_max >= 6 and g >= 34:
                    cb = -0.114572 * r - 0.385428 * g + 0.500000 * b
                    cr = 0.500000 * r - 0.454153 * g - 0.045847 * b
                    dc = (cb - bg_cb) * (cb - bg_cb) + (cr - bg_cr) * (cr - bg_cr)
                    if dc <= ycbcr_dist_sq_limit:
                        return True
                dr = r - bg_r
                dg = g - bg_g
                db = b - bg_b
                return (dr * dr + dg * dg + db * db) <= tol_sq
        else:
            ycbcr_dist_sq_limit = 50.0 * 50.0

            def _is_bg_pixel(r: int, g: int, b: int) -> bool:
                mx = r if r > b else b
                d_max = g - mx
                if d_max >= 18 and g >= 68:
                    return True
                if d_max >= 12 and g >= 44 and (d_max * 100 >= g * 30):
                    return True
                if d_max >= 10 and g >= 50:
                    cb = -0.114572 * r - 0.385428 * g + 0.500000 * b
                    cr = 0.500000 * r - 0.454153 * g - 0.045847 * b
                    dc = (cb - bg_cb) * (cb - bg_cb) + (cr - bg_cr) * (cr - bg_cr)
                    if dc <= ycbcr_dist_sq_limit:
                        return True
                dr = r - bg_r
                dg = g - bg_g
                db = b - bg_b
                return (dr * dr + dg * dg + db * db) <= tol_sq
    else:
        def _is_bg_pixel(r: int, g: int, b: int) -> bool:
            dr = r - bg_r
            dg = g - bg_g
            db = b - bg_b
            return (dr * dr + dg * dg + db * db) <= tol_sq

    # 2. Flood-fill exterior + vaciado de huecos interiores de croma verde
    # mask: 0 = sujeto, 1 = fondo confirmado
    mask = bytearray(n)
    queue: collections.deque[int] = collections.deque()

    # Semillas exteriores (borde + transparencia preexistente si estamos relimpiando)
    if already_keyed:
        for idx in range(n):
            if data[idx * 4 + 3] < 16:
                mask[idx] = 1
                queue.append(idx)
    for idx in border_indices:
        if mask[idx]:
            continue
        off = idx * 4
        if data[off + 3] < 16 or _is_bg_pixel(data[off], data[off + 1], data[off + 2]):
            mask[idx] = 1
            queue.append(idx)

    # Semillas de huecos interiores encerrados (ej. hueco entre espada y abrigo,
    # entre brazo y torso, entre dedos) — solo en modo croma verde
    if use_green_mode:
        hole_min_g = 68 if aggressive else 90
        hole_min_dmax = 30 if aggressive else 44
        hole_min_ratio = 28 if aggressive else 36  # en porcentaje (0..100)
        hole_min_span = 40 if aggressive else 56

        for idx in range(n):
            if mask[idx]:
                continue
            off = idx * 4
            a = data[off + 3]
            if a < 16:
                mask[idx] = 1
                queue.append(idx)
                continue
            r, g, b = data[off], data[off + 1], data[off + 2]
            if g < hole_min_g:
                continue
            mx = r if r > b else b
            d_max = g - mx
            if d_max < hole_min_dmax:
                continue
            mn = r if r < b else b
            if (g - mn) < hole_min_span:
                continue
            if d_max * 100 < g * hole_min_ratio:
                continue
            # Guardia de tono: descartar cian/turquesa fuerte (B >> R) o amarillo oliva (R >> B)
            rb_diff = r - b if r >= b else b - r
            if rb_diff > max(28, int(0.90 * d_max)):
                continue
            mask[idx] = 1
            queue.append(idx)

    # BFS 4-conectado para expandir tanto fondo exterior como huecos interiores
    while queue:
        idx = queue.popleft()
        x = idx % w
        y = idx // w
        if x > 0:
            nb = idx - 1
            if not mask[nb]:
                off = nb * 4
                if data[off + 3] < 16 or _is_bg_pixel(data[off], data[off + 1], data[off + 2]):
                    mask[nb] = 1
                    queue.append(nb)
        if x + 1 < w:
            nb = idx + 1
            if not mask[nb]:
                off = nb * 4
                if data[off + 3] < 16 or _is_bg_pixel(data[off], data[off + 1], data[off + 2]):
                    mask[nb] = 1
                    queue.append(nb)
        if y > 0:
            nb = idx - w
            if not mask[nb]:
                off = nb * 4
                if data[off + 3] < 16 or _is_bg_pixel(data[off], data[off + 1], data[off + 2]):
                    mask[nb] = 1
                    queue.append(nb)
        if y + 1 < h:
            nb = idx + w
            if not mask[nb]:
                off = nb * 4
                if data[off + 3] < 16 or _is_bg_pixel(data[off], data[off + 1], data[off + 2]):
                    mask[nb] = 1
                    queue.append(nb)

    # Limpieza rápida de motas aisladas (píxeles rodeados por >= 3 vecinos de fondo)
    speck_passes = 2 if aggressive else 1
    for _ in range(speck_passes):
        to_kill: List[int] = []
        for idx in range(n):
            if mask[idx]:
                continue
            x = idx % w
            y = idx // w
            bg_n = 0
            if x == 0 or mask[idx - 1]:
                bg_n += 1
            if x + 1 == w or mask[idx + 1]:
                bg_n += 1
            if y == 0 or mask[idx - w]:
                bg_n += 1
            if y + 1 == h or mask[idx + w]:
                bg_n += 1
            if bg_n >= 3:
                to_kill.append(idx)
        for idx in to_kill:
            mask[idx] = 1

    # 3. Transformada de distancia multi-anillo desde el fondo hacia el primer plano
    max_spill_ring = 14 if aggressive else 5
    edge_band = 2 if aggressive else 2
    dist_bg = bytearray(n)  # 0 = fondo; 1..max_spill_ring = anillos; 255 = interior profundo
    bfs_q: collections.deque[int] = collections.deque()

    # Inicializar anillo 1 (primer plano tocando fondo) y marcar interior profundo como 255
    for idx in range(n):
        if mask[idx]:
            continue
        x = idx % w
        y = idx // w
        if (
            (x > 0 and mask[idx - 1])
            or (x + 1 < w and mask[idx + 1])
            or (y > 0 and mask[idx - w])
            or (y + 1 < h and mask[idx + w])
        ):
            dist_bg[idx] = 1
            bfs_q.append(idx)
        else:
            dist_bg[idx] = 255

    while bfs_q:
        idx = bfs_q.popleft()
        d = dist_bg[idx]
        if d >= max_spill_ring:
            continue
        nd = d + 1
        x = idx % w
        y = idx // w
        if x > 0:
            nb = idx - 1
            if dist_bg[nb] == 255:
                dist_bg[nb] = nd
                bfs_q.append(nb)
        if x + 1 < w:
            nb = idx + 1
            if dist_bg[nb] == 255:
                dist_bg[nb] = nd
                bfs_q.append(nb)
        if y > 0:
            nb = idx - w
            if dist_bg[nb] == 255:
                dist_bg[nb] = nd
                bfs_q.append(nb)
        if y + 1 < h:
            nb = idx + w
            if dist_bg[nb] == 255:
                dist_bg[nb] = nd
                bfs_q.append(nb)

    # 4. Construcción del Trimap + Matte continuo Vlahos/Keylight + Matte Choke (Shrink)
    raw_alpha = bytearray(n)
    base_tol = math.sqrt(tol_sq)
    soft_span = float(max(1, feather_band))

    for idx in range(n):
        if mask[idx]:
            raw_alpha[idx] = 0
            continue
        d = dist_bg[idx]
        off = idx * 4
        orig_a = data[off + 3]

        if d > edge_band:
            raw_alpha[idx] = orig_a if already_keyed else 255
            continue

        r, g, b = data[off], data[off + 1], data[off + 2]
        if use_green_mode:
            mx = r if r > b else b
            avg = 0.5 * (r + b)
            d_max = g - mx
            d_avg = g - avg
            # Exceso verde híbrido (Vlahos + Keylight)
            g_excess = g - (0.55 * mx + 0.45 * avg)
            g_ratio = d_max / float(max(g, 24))

            # Comprobar si el píxel tiene respaldo de interior profundo (protege puntas finas)
            has_deeper_nb = False
            if d == 1:
                x = idx % w
                y = idx // w
                if (
                    (x > 0 and dist_bg[idx - 1] >= 2)
                    or (x + 1 < w and dist_bg[idx + 1] >= 2)
                    or (y > 0 and dist_bg[idx - w] >= 2)
                    or (y + 1 < h and dist_bg[idx + w] >= 2)
                ):
                    has_deeper_nb = True

            if aggressive:
                if d == 1:
                    # Anillo 1: capa de transición VAE — Matte Choke agresivo
                    if d_max >= 3 or (g_excess >= 4.0 and g >= 32) or g_ratio >= 0.08:
                        a_val = 0
                    elif has_deeper_nb:
                        # Contracción sub-píxel de borde para evitar escalonado/residuo
                        # incluso en píxeles desaturados mezclados con el fondo
                        cb, cr = _rgb_to_cbcr_bt709(r, g, b)
                        c_dist = math.hypot(cb - bg_cb, cr - bg_cr)
                        if c_dist < 105.0 and d_avg > -4.0:
                            a_val = 0
                        else:
                            # Suavizado de anti-aliasing en anillo exterior
                            a_val = int(max(0, min(140, 120 - max(0.0, d_avg) * 18.0)))
                    else:
                        # Punta muy fina (1-2 px): conservar con anti-aliasing limpio si no es verde
                        a_val = 165 if d_max <= 0 else 0
                elif d == 2:
                    # Anillo 2: proteger dedos/puntas finas — solo suavizar si hay green spill real
                    if d_max >= 8 or g_excess >= 12.0 or g_ratio >= 0.16:
                        t = max(0.0, 1.0 - max(d_max / 18.0, g_excess / 22.0))
                        a_val = int(255.0 * t * 0.70)
                    elif d_max >= 3 or g_excess >= 5.0:
                        t = max(0.55, 1.0 - max(d_max / 18.0, g_excess / 22.0))
                        a_val = int(255.0 * t)
                    else:
                        a_val = 255
                else:
                    a_val = 255
            else:
                if d == 1:
                    if d_max > 0:
                        a_val = max(0, min(255, int(255.0 * (1.0 - d_max / (soft_span + 12.0)))))
                    else:
                        a_val = 210
                else:
                    a_val = 255

            if already_keyed:
                a_val = min(a_val, orig_a)
            raw_alpha[idx] = max(0, min(255, a_val))
        else:
            if d == 1:
                dist_rgb = math.sqrt((r - bg_r) ** 2 + (g - bg_g) ** 2 + (b - bg_b) ** 2)
                if dist_rgb < base_tol + soft_span:
                    t = max(0.0, min(1.0, (dist_rgb - base_tol * 0.85) / (soft_span + 12.0)))
                    raw_alpha[idx] = int(255.0 * t)
                else:
                    raw_alpha[idx] = 255
            else:
                raw_alpha[idx] = 255

    # 5. Despill verde multi-zona con preservación de luminancia Rec.709
    #    (antes de Guided Filter para que la guía de luminancia no tenga borde verde!)
    despilled_rgb = bytearray(n * 3)
    spill_map = bytearray(n)  # 0..255 intensidad de spill detectado por píxel

    for idx in range(n):
        off4 = idx * 4
        off3 = idx * 3
        r, g, b = data[off4], data[off4 + 1], data[off4 + 2]
        if mask[idx] or not use_green_mode:
            despilled_rgb[off3] = r
            despilled_rgb[off3 + 1] = g
            despilled_rgb[off3 + 2] = b
            continue

        d = dist_bg[idx]
        if d <= max_spill_ring:
            # Transición progresiva: en borde (d<=3) usamos límite agresivo avg(R,B),
            # reduciendo gradualmente hacia max(R,B) al adentrarse en la figura.
            if aggressive:
                if d <= 3:
                    avg_w = 1.0
                    luma_r = 0.25
                    margin = -2.0 if d == 1 else 0.0
                elif d <= 8:
                    t = (d - 3) / 5.0
                    avg_w = 1.0 * (1.0 - t) + 0.40 * t
                    luma_r = 0.35
                    margin = 0.0
                else:
                    t = (d - 8) / max(1.0, float(max_spill_ring - 8))
                    avg_w = 0.40 * (1.0 - t)
                    luma_r = 0.45
                    margin = 2.0 * t
            else:
                avg_w = 0.65 if d == 1 else (0.35 if d == 2 else 0.0)
                luma_r = 0.35
                margin = 4.0 if d <= 2 else 8.0

            nr, ng, nb, sp = _despill_green_pixel(
                r, g, b, avg_weight=avg_w, luma_restore=luma_r, margin=margin
            )
            despilled_rgb[off3] = nr
            despilled_rgb[off3 + 1] = ng
            despilled_rgb[off3 + 2] = nb
            spill_map[idx] = min(255, int(sp * 2.0))
        else:
            # Zona interior profunda: despill global conservador (solo elimina rebote verde
            # antinatural como manchas de luz verde en hombros/mangas sin tocar marrones/piel)
            if aggressive:
                nr, ng, nb, sp = _despill_green_pixel(
                    r, g, b, avg_weight=0.0, luma_restore=0.50, margin=10.0
                )
            else:
                nr, ng, nb, sp = r, g, b, 0.0
            despilled_rgb[off3] = nr
            despilled_rgb[off3 + 1] = ng
            despilled_rgb[off3 + 2] = nb
            spill_map[idx] = min(255, int(sp * 2.0))

    despilled_img = Image.frombytes("RGB", (w, h), bytes(despilled_rgb))

    # 6. Refinamiento preservador de bordes mediante Guided Filter (He et al. TPAMI 2013)
    #    Radio compacto (r=1..2) confinado estrictamente a la banda exterior (d<=2)
    #    para lograr anti-aliasing sub-píxel sin adelgazar dedos, cuernos ni hojas finas.
    matte_img = Image.frombytes("L", (w, h), bytes(raw_alpha))
    guide_l = despilled_img.convert("L")
    guided_l = _guided_filter_alpha(
        guide_l,
        matte_img,
        radius=1 if aggressive else 1,
        eps=0.005 if aggressive else 0.010,
    )
    guided_bytes = guided_l.tobytes()

    # Confinar el Guided Filter estrictamente a la banda del trimap (d <= 2) y aplicar Clip Black/White
    final_alpha = bytearray(n)
    clip_lo = 16 if aggressive else 10
    clip_hi = 236 if aggressive else 246
    clip_span = float(max(1, clip_hi - clip_lo))

    for idx in range(n):
        if mask[idx]:
            final_alpha[idx] = 0
            continue
        d = dist_bg[idx]
        if d > edge_band:
            final_alpha[idx] = raw_alpha[idx]
            continue

        # Combinar el matte guiado con el raw_alpha para no reintroducir píxeles
        # verdes ya anulados por el Matte Choke en el anillo 1 ni erosionar dedos en anillo 2
        ra = raw_alpha[idx]
        ga = guided_bytes[idx]
        if aggressive and d == 1:
            if ra == 0:
                a_val = 0
            else:
                a_val = int(0.55 * min(ra, ga) + 0.45 * ga)
        elif aggressive and d == 2:
            # En anillo 2: si el píxel ya es limpio (ra == 255), conservar opacidad sólida
            # salvo leve anti-aliasing donde el borde real sea adyacente
            if ra == 255:
                a_val = max(210, ga)
            else:
                a_val = int(0.50 * ra + 0.50 * ga)
        else:
            a_val = ga

        # Clip Black / Clip White (Keylight alpha contrast)
        if a_val <= clip_lo:
            final_alpha[idx] = 0
        elif a_val >= clip_hi:
            final_alpha[idx] = 255
        else:
            final_alpha[idx] = int(255.0 * (a_val - clip_lo) / clip_span)

    # 7. Descontaminación de color de primer plano (Nuke EdgeExtend / Convolución Normalizada)
    #    + Limpieza de ringing magenta opuesto del VAE en la banda de contorno
    core_mask_bytes = bytearray(n)
    min_core_dist = 3 if aggressive else 2
    for idx in range(n):
        if final_alpha[idx] < 250 or dist_bg[idx] < min_core_dist:
            continue
        off3 = idx * 3
        r, g, b = despilled_rgb[off3], despilled_rgb[off3 + 1], despilled_rgb[off3 + 2]
        if use_green_mode:
            mx = r if r > b else b
            mn = r if r < b else b
            # Solo píxeles limpios (sin spill verde ni ringing magenta) alimentan el EdgeExtend
            if (g - mx) > 6 or (mn - g) > 14 or spill_map[idx] > 18:
                continue
        core_mask_bytes[idx] = 255

    core_mask_img = Image.frombytes("L", (w, h), bytes(core_mask_bytes))
    ext_rgb_bytes, ext_sup_bytes = _edge_extend_rgb(
        despilled_img,
        core_mask_img,
        radii=(2.0, 5.0, 12.0) if aggressive else (2.0, 6.0),
    )

    out_rgba = bytearray(n * 4)
    for idx in range(n):
        a = final_alpha[idx]
        off4 = idx * 4
        if a == 0:
            # Cero RGB en fondo transparente: sin residuos verdes ni en canal RGB puro
            out_rgba[off4] = 0
            out_rgba[off4 + 1] = 0
            out_rgba[off4 + 2] = 0
            out_rgba[off4 + 3] = 0
            continue

        off3 = idx * 3
        r = despilled_rgb[off3]
        g = despilled_rgb[off3 + 1]
        b = despilled_rgb[off3 + 2]
        d = dist_bg[idx]
        has_sup = ext_sup_bytes[idx] >= 6

        if has_sup and (a < 250 or (aggressive and d <= 5)):
            er = ext_rgb_bytes[off3]
            eg = ext_rgb_bytes[off3 + 1]
            eb = ext_rgb_bytes[off3 + 2]

            blend = 0.0
            if a < 250:
                # Semitransparentes: reemplazo/descontaminación progresiva hacia color interior limpio
                af = a / 255.0
                blend = 1.0 - (af ** 1.35)
                if aggressive and d <= 2:
                    blend = max(blend, 0.72 if d == 1 else 0.45)

            if use_green_mode and aggressive and d <= 3:
                # Píxeles opacos en los 2-3 px exteriores con spill verde residual
                sp = spill_map[idx]
                if sp >= 6:
                    blend = max(blend, min(0.85, 0.35 + sp / 90.0))

            if use_green_mode and aggressive and d <= 5:
                # Detectar ringing magenta opuesto del VAE: min(R, B) - G anormalmente alto
                # frente a un interior no-magenta (protege rojos puros donde B es bajo)
                mn = r if r < b else b
                mag_ex = mn - g
                ext_mag = (er if er < eb else eb) - eg
                if mag_ex >= 12 and (mag_ex - max(0, ext_mag)) >= 10:
                    mag_w = min(0.80, (mag_ex - 8) / 28.0) * (1.0 - (d - 1) / 6.0)
                    blend = max(blend, mag_w)

            if blend > 0.0:
                if blend > 1.0:
                    blend = 1.0
                inv_b = 1.0 - blend
                r = int(r * inv_b + er * blend + 0.5)
                g = int(g * inv_b + eg * blend + 0.5)
                b = int(b * inv_b + eb * blend + 0.5)

        # Garantía final anti-verde en todo píxel semitransparente o de borde exterior
        if use_green_mode and (a < 250 or (aggressive and d <= 2)):
            mx = r if r > b else b
            if g > mx:
                g = mx

        out_rgba[off4] = r
        out_rgba[off4 + 1] = g
        out_rgba[off4 + 2] = b
        out_rgba[off4 + 3] = a

    out = Image.frombytes("RGBA", (w, h), bytes(out_rgba))
    return out, method


def remove_background_chromakey_floodfill(
    img: Image.Image,
    *,
    color_tolerance: int = 44,
    feather_band: int = 24,
    aggressive: bool = False,
    force_green: bool = False,
    reclean_existing: bool = False,
) -> Tuple[Image.Image, str]:
    """Alias compatible hacia atrás que delega al motor VFX `remove_background_chromakey_vfx`."""
    return remove_background_chromakey_vfx(
        img,
        aggressive=aggressive,
        force_green=force_green,
        reclean_existing=reclean_existing,
        color_tolerance=color_tolerance,
        feather_band=feather_band,
    )


def ensure_transparent_png(
    path: Path,
    model_key: str,
    *,
    backend: str = "auto",
    keep_raw: bool = False,
    chroma_mode: str = "auto",
    reclean: bool = False,
) -> Dict[str, Any]:
    """
    Garantiza que `path` sea un PNG RGBA con fondo transparente real.
    Devuelve un dict de metadatos para registrar en `<id>.json`.

    - Para `minimax`, `chroma_mode="auto"` activa el perfil `"aggressive"`
      (Vlahos + BT.709 YCbCr + huecos interiores + Matte Choke + Guided Filter +
      despill Rec.709 + limpieza de ringing magenta + EdgeExtend).
    - Si `reclean=True` y la imagen ya tiene alfa (p. ej. un render previo de
      MiniMax), re-ejecuta limpieza de huecos verdes, despill y descontaminación
      de bordes sin necesidad de volver a renderizar.
    """
    path = Path(path)
    with Image.open(path) as opened:
        img = opened.copy()

    use_aggressive = (
        chroma_mode == "aggressive"
        or (chroma_mode == "auto" and is_minimax_model(model_key))
    )
    force_green = is_minimax_model(model_key)

    before = inspect_alpha(img)
    if before["has_real_transparency"] and not reclean:
        # Ya viene con canal alfa nativo (p. ej. Qwen-Image-2.1-Turbo) o ya procesado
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
        if not raw_path.exists():
            img.save(raw_path, format="PNG")

    result_img: Optional[Image.Image] = None
    method = ""

    if not before["has_real_transparency"] and backend in ("auto", "rembg"):
        rembg_img = _try_rembg(img)
        if rembg_img is not None:
            info = inspect_alpha(rembg_img)
            if info["has_real_transparency"]:
                # En MiniMax, aunque rembg genere el matte inicial, aplicar despill +
                # vaciado de huecos croma + EdgeExtend elimina el borde verde residual.
                if use_aggressive:
                    result_img, _ = remove_background_chromakey_vfx(
                        rembg_img,
                        aggressive=True,
                        force_green=force_green,
                        reclean_existing=True,
                    )
                    method = "rembg+vfx-despill"
                else:
                    result_img = rembg_img
                    method = "rembg"

    if result_img is None:
        if backend == "rembg" and not before["has_real_transparency"]:
            raise RuntimeError(
                "Se pidió --alpha-backend rembg pero `rembg` no está instalado "
                "(instala `pip install rembg onnxruntime` o usa `--alpha-backend auto`)."
            )
        result_img, method = remove_background_chromakey_vfx(
            img,
            aggressive=use_aggressive,
            force_green=force_green,
            reclean_existing=bool(before["has_real_transparency"]),
        )
        if before["has_real_transparency"] and reclean:
            method = f"{method}-reclean"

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
        "chroma_mode": "aggressive" if use_aggressive else "standard",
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
    p.add_argument(
        "--model",
        default="manual",
        help="clave de modelo (usa 'minimax' para activar el perfil chroma agresivo)",
    )
    p.add_argument(
        "--chroma-mode",
        choices=["auto", "aggressive", "standard"],
        default="auto",
        help="perfil de chroma-key (auto -> aggressive en minimax, standard en el resto)",
    )
    p.add_argument(
        "--reclean",
        action="store_true",
        help="re-aplicar limpieza de huecos verdes, despill y EdgeExtend sobre PNG ya con canal alfa",
    )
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
            res = ensure_transparent_png(
                dest,
                args.model,
                backend=args.backend,
                keep_raw=args.keep_raw,
                chroma_mode=args.chroma_mode,
                reclean=args.reclean,
            )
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
