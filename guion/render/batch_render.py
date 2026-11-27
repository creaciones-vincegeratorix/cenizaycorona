#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
batch_render.py — Renderizado por lotes de "Ceniza y Corona" con `sd-cli`
para Qwen-Image-2.1-Turbo (Q8_0) y MiniMax-H3-Image (Q8_0).

Por defecto, ejecutar simplemente:
    python3 guion/render/batch_render.py

hace todo el flujo completo de forma reanudable:
  1. Lee todo el esquema de `guion/render/prompts.json`:
       * Los 18 personajes foreground (`characters`) -> PNG RGBA transparentes en `fg/<personaje>/`
       * Las 222 escenas (`images`) -> PNG en `<id>/`
  2. Fase 1 — `qwen` (`abenzerps/Qwen-Image-2.1-Turbo-Quantized`, Q8_0):
       * Descarga automática de pesos faltantes vía `model_downloader.py`
       * Renderiza todos los prompts en `<out-dir>/qwen/` con `sd-cli` optimizado
         (`--sigmas qwen-image-2.1-turbo --steps 8 --cfg-scale 1.0 --sampling-method euler`)
       * Personajes FG con salida RGBA nativa de Qwen-Image-2.1 + verificación/fallback alfa
       * Ejecuta `contact_sheet.py` -> `<out-dir>/qwen/_contact_sheets/`
  3. Fase 2 — `minimax` (`unsloth/MiniMax-H3-Image-GGUF`, Q8_0):
       * Descarga automática de pesos faltantes vía `model_downloader.py`
       * Renderiza todos los prompts en `<out-dir>/minimax/` con `sd-cli` optimizado
         (`--sigmas minimax-h3-image --steps 6 --cfg-scale 1.0 --sampling-method euler --rng cpu`)
       * Personajes FG con prompting agresivo de estudio chroma #00FF00 + pipeline VFX
         (Vlahos/BT.709 YCbCr, vaciado de huecos interiores, Matte Choke, Guided Filter,
         despill Rec.709 y descontaminación de bordes EdgeExtend)
       * Ejecuta `contact_sheet.py` -> `<out-dir>/minimax/_contact_sheets/`

Ejemplos
--------
# Flujo completo por defecto (descarga si falta -> Qwen Q8_0 + contact sheet -> MiniMax Q8_0 + contact sheet)
python3 guion/render/batch_render.py

# Ver qué descargaría y qué comandos ejecutaría sin descargar ni renderizar nada
python3 guion/render/batch_render.py --dry-run

# Solo descargar los pesos Q8_0 (sin renderizar todavía)
python3 guion/render/batch_render.py --download-only

# Solo personajes FG transparentes con ambos modelos, 1 variante
python3 guion/render/batch_render.py --only fg --variants 1

# Solo un modelo y un arco concreto
python3 guion/render/batch_render.py --models qwen --arco 0 --variants 1

# Ruta alternativa vía API Google AI Studio (Nano Banana, clave AISTUDIO_API_KEY en .env):
# 1) Comprobar límites primero sin gastar cuota
python3 guion/render/batch_render.py --model nanobanana --check-limits
# 2) Generar imágenes respetando límites RPM/RPD -> renders/nanobanana/ + contact sheet
python3 guion/render/batch_render.py --model nanobanana --rpm 10 --rpd 1000
"""

from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import json
import logging
import os
import re
import shlex
import signal
import subprocess
import sys
import threading
import time
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import contact_sheet  # noqa: E402
import model_downloader  # noqa: E402
import nanobanana_api  # noqa: E402
import transparency  # noqa: E402


DEFAULT_SD_CLI = "/home/erickfmm/programas/stable-diffusion.cpp/build/bin/sd-cli"
DEFAULT_JSON = SCRIPT_DIR / "prompts.json"
DEFAULT_OUT_DIR = SCRIPT_DIR / "renders"
DEFAULT_MODELS_DIR = model_downloader.DEFAULT_MODELS_DIR


# --------------------------------------------------------------------------- #
# Presets optimizados según las model cards oficiales y stable-diffusion.cpp
# --------------------------------------------------------------------------- #

PRESETS: Dict[str, Dict[str, Any]] = {
    # Qwen-Image-2.1-Turbo Quantized (https://huggingface.co/abenzerps/Qwen-Image-2.1-Turbo-Quantized)
    # Cuantizado de Qwen/Qwen-Image-2.1-Turbo:
    #   - 8 pasos con schedule oficial `--sigmas qwen-image-2.1-turbo`
    #   - CFG = 1.0 (sin negative prompt efectivo) · Euler · dimensiones múltiplos de 32
    #   - Prefix KV cache activo por defecto en sd-cli; soporte nativo RGBA por prompt
    "qwen": {
        "folder": "qwen",
        "sigmas": "qwen-image-2.1-turbo",
        "steps": 8,
        "cfg_scale": 1.0,
        "sampling_method": "euler",
        "size_flags": ["--width", "--height"],
        "rng": "cpu",
        "supports_negative_prompt": False,  # con CFG=1.0 el negative prompt no tiene efecto
        "native_rgba": True,
        "width": 1024,
        "height": 1024,
        "dim_multiple": 32,
    },
    # MiniMax-H3-Image GGUF (https://huggingface.co/unsloth/MiniMax-H3-Image-GGUF)
    # Cuantizado de MiniMaxAI/MiniMax-H3-Image:
    #   - Estricto 6 pasos con `--sigmas minimax-h3-image`
    #   - Estricto CFG = 1.0 (negative prompt NO soportado) · Euler · `--rng cpu`
    #   - Dimensiones múltiplos de 32; VAE RGB -> FG con croma verde + alfa RGBA
    "minimax": {
        "folder": "minimax",
        "sigmas": "minimax-h3-image",
        "steps": 6,
        "cfg_scale": 1.0,
        "sampling_method": "euler",
        "size_flags": ["-W", "-H"],
        "rng": "cpu",
        "supports_negative_prompt": False,
        "native_rgba": False,
        "width": 1024,
        "height": 1024,
        "dim_multiple": 32,
    },
}


# --------------------------------------------------------------------------- #
# Utilidades de sistema y formato
# --------------------------------------------------------------------------- #

_LOCK = threading.Lock()
_STOP = threading.Event()


def detect_physical_cores() -> int:
    """Detecta núcleos físicos en Linux (ideal para GGML/AVX2 en CPUs con SMT)."""
    try:
        pairs = set()
        phys_id: Optional[str] = None
        core_id: Optional[str] = None
        with open("/proc/cpuinfo", "r", encoding="utf-8") as fh:
            for line in fh:
                if not line.strip():
                    if phys_id is not None and core_id is not None:
                        pairs.add((phys_id, core_id))
                    phys_id = None
                    core_id = None
                elif line.startswith("physical id"):
                    phys_id = line.split(":", 1)[1].strip()
                elif line.startswith("core id"):
                    core_id = line.split(":", 1)[1].strip()
            if phys_id is not None and core_id is not None:
                pairs.add((phys_id, core_id))
        if pairs:
            return len(pairs)
    except OSError:
        pass
    return max(1, (os.cpu_count() or 4) // 2)


def align_up(value: int, multiple: int = 32) -> int:
    """Alinea dimensiones al múltiplo requerido por Qwen-Image-2.1 y MiniMax-H3-Image."""
    if multiple <= 1:
        return value
    return ((int(value) + multiple - 1) // multiple) * multiple


def human_secs(seconds: float) -> str:
    seconds = int(seconds)
    h, rem = divmod(seconds, 3600)
    m, s = divmod(rem, 60)
    if h:
        return f"{h}h{m:02d}m{s:02d}s"
    if m:
        return f"{m}m{s:02d}s"
    return f"{s}s"


def parse_duration(text: str) -> float:
    """Admite '90', '90s', '45m', '8h', '1d' y combinaciones tipo '8h30m'."""
    text = text.strip().lower()
    if not text:
        raise argparse.ArgumentTypeError("duración vacía")
    total = 0.0
    matched = False
    for value, unit in re.findall(r"(\d+(?:\.\d+)?)\s*([dhms]?)", text):
        if not value:
            continue
        matched = True
        v = float(value)
        total += {"": 1.0, "s": 1.0, "m": 60.0, "h": 3600.0, "d": 86400.0}[unit] * v
    if not matched:
        raise argparse.ArgumentTypeError(f"duración no reconocida: {text!r}")
    return total


def stable_seed(*parts: Any) -> int:
    """Semilla reproducible derivada del id y la variante."""
    blob = "|".join(str(p) for p in parts).encode("utf-8")
    return int(hashlib.sha1(blob).hexdigest()[:8], 16) % (2**31 - 1)


logger = logging.getLogger("batch_render")


class _FlushingStreamHandler(logging.StreamHandler):
    """StreamHandler que vacía el buffer en cada línea (ideal para nohup > archivo.out)."""

    def emit(self, record: logging.LogRecord) -> None:
        super().emit(record)
        self.flush()


def setup_logging(level_name: str = "DEBUG", log_output: Optional[str] = None) -> None:
    """Configura el sistema estándar `logging` (por defecto en nivel DEBUG)."""
    level = getattr(logging, str(level_name).upper(), logging.DEBUG)
    fmt = logging.Formatter(
        fmt="%(asctime)s [%(levelname)-5s] [%(name)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    root = logging.getLogger()
    root.setLevel(level)
    root.handlers.clear()

    stream_handler = _FlushingStreamHandler(sys.stdout)
    stream_handler.setLevel(level)
    stream_handler.setFormatter(fmt)
    root.addHandler(stream_handler)

    if log_output:
        log_path = Path(log_output)
        log_path.parent.mkdir(parents=True, exist_ok=True)
        file_handler = logging.FileHandler(log_path, encoding="utf-8")
        file_handler.setLevel(level)
        file_handler.setFormatter(fmt)
        root.addHandler(file_handler)

    # Evitar ruido binario de librerías de terceros mientras nuestros módulos quedan en DEBUG
    logging.getLogger("urllib3").setLevel(logging.WARNING)
    logging.getLogger("PIL").setLevel(logging.WARNING)


def log(msg: str, level: int = logging.INFO) -> None:
    logger.log(level, "%s", msg)


# --------------------------------------------------------------------------- #
# Modelo de datos y construcción de trabajos desde todo el esquema de prompts.json
# --------------------------------------------------------------------------- #

@dataclass
class RenderJob:
    id: str
    prompt: str
    negative_prompt: str = ""
    model_key: str = "qwen"
    kind: str = "scene"          # "fg" | "scene"
    transparent: bool = False
    is_symbolic: bool = False
    style_suffix: str = ""
    char_key: str = ""
    seed: Optional[int] = None
    variant: int = 1
    variants: int = 1
    width: Optional[int] = None
    height: Optional[int] = None
    steps: Optional[int] = None
    cfg_scale: Optional[float] = None
    sampling_method: Optional[str] = None
    sigmas: Optional[str] = None
    model: Optional[str] = None
    llm: Optional[str] = None
    vae: Optional[str] = None
    extra_args: List[str] = field(default_factory=list)
    # Metadatos del guion
    arco: Any = None
    capitulo: Any = None
    escena: Any = None
    subescena: Any = None
    nombre: str = ""
    titulo: str = ""
    archivo: str = ""
    notes: str = ""

    def output_folder(self, model_out_dir: Path) -> Path:
        if self.kind == "fg":
            sub = self.char_key or (self.id[3:] if self.id.startswith("fg-") else self.id)
            return model_out_dir / "fg" / sub
        return model_out_dir / self.id

    def stem(self) -> str:
        base = self.char_key if (self.kind == "fg" and self.char_key) else self.id
        return f"{base}-v{self.variant:02d}" if self.variants > 1 else base


def _fg_style_for_character(char_key: str, style_cfg: Dict[str, Any]) -> str:
    """
    Estilo coherente con el guion pero limpio de menciones a escenarios/fondos
    (como 'Japanese detention facility' o 'late-medieval European setting') para
    que el modelo no pinte decorados detrás del sprite transparente.
    """
    if char_key == "kazuki_moderno":
        return (
            "gritty photorealistic cinematic character art, muted desaturated colours, "
            "clean studio lighting, highly detailed, no text, no watermark"
        )
    return (
        "dark fantasy oil painting character art, muted desaturated palette with "
        "selective warm accents, painterly visible brushwork, dramatic chiaroscuro "
        "lighting on the figure, highly detailed, no text, no watermark, no logo, no signature"
    )


def _normalize_char_description(char_key: str, raw_desc: str, all_chars: Dict[str, str]) -> str:
    """
    Si una descripción de variante empieza con referencia relativa ('the same priest's body...'),
    la ancla brevemente para que el sprite standalone sea autocontenido.
    """
    desc = raw_desc.strip()
    if char_key == "eberardo_poseido" and desc.lower().startswith("the same priest"):
        return (
            "Eberardo de Liria, 40, weathered village priest-healer with grey-streaked "
            "dark brown hair and stubble, " + desc
        )
    return desc


def build_jobs(data: Dict[str, Any], cli: argparse.Namespace) -> List[RenderJob]:
    """
    Construye la lista completa de trabajos a partir de TODO el esquema de prompts.json:
      - `characters`: 18 personajes foreground transparentes (`kind='fg'`, `transparent=True`)
      - `fg_characters` (opcional): lista explícita de foregrounds si existe
      - `images`: todas las escenas del guion (respetando `transparent`/`layer='fg'` si se indica)
    """
    defaults = data.get("defaults", {}) or {}
    style_cfg = data.get("style", {}) or {}
    default_variants = int(defaults.get("variants", 1))
    default_seed = defaults.get("seed")
    default_w = defaults.get("width", 1024)
    default_h = defaults.get("height", 1024)

    jobs: List[RenderJob] = []
    seen: set = set()

    # 1) Personajes foreground (`characters`) -> SIEMPRE transparentes
    if cli.only in ("all", "fg"):
        characters = data.get("characters", {}) or {}
        if isinstance(characters, dict):
            for char_key, raw_desc in characters.items():
                jid = char_key if char_key.startswith("fg-") else f"fg-{char_key}"
                if jid in seen:
                    raise SystemExit(f"ID duplicado en el JSON: {jid}")
                seen.add(jid)

                desc = _normalize_char_description(char_key, str(raw_desc), characters)
                is_sym = char_key.endswith("_simbolo") or "only as an absence" in desc.lower()
                jobs.append(
                    RenderJob(
                        id=jid,
                        prompt=desc,
                        kind="fg",
                        transparent=True,
                        is_symbolic=is_sym,
                        style_suffix=_fg_style_for_character(char_key, style_cfg),
                        char_key=char_key,
                        seed=default_seed,
                        variants=default_variants,
                        width=cli.fg_width or default_w,
                        height=cli.fg_height or default_h,
                        arco="fg",
                        nombre=char_key,
                        titulo=f"FG · {char_key}",
                        archivo=str(data.get("guion", "")),
                        notes="Personaje foreground transparente (prompts.json -> characters)",
                    )
                )

        # Lista opcional `fg_characters` por si se amplía el esquema en el futuro
        for item in data.get("fg_characters", []) or []:
            raw_id = item["id"]
            char_key = raw_id[3:] if raw_id.startswith("fg-") else raw_id
            jid = raw_id if raw_id.startswith("fg-") else f"fg-{raw_id}"
            if jid in seen:
                raise SystemExit(f"ID duplicado en el JSON: {jid}")
            seen.add(jid)
            params = item.get("params", {}) or {}
            jobs.append(
                RenderJob(
                    id=jid,
                    prompt=item["prompt"].strip(),
                    negative_prompt=item.get("negative_prompt", "") or params.get("negative_prompt", ""),
                    kind="fg",
                    transparent=True,
                    is_symbolic=bool(item.get("is_symbolic", False)),
                    style_suffix=item.get("style_suffix", _fg_style_for_character(char_key, style_cfg)),
                    char_key=char_key,
                    seed=item.get("seed", params.get("seed", default_seed)),
                    variants=int(item.get("variants", params.get("variants", default_variants))),
                    width=item.get("width", params.get("width", cli.fg_width or default_w)),
                    height=item.get("height", params.get("height", cli.fg_height or default_h)),
                    steps=item.get("steps", params.get("steps")),
                    cfg_scale=item.get("cfg_scale", params.get("cfg_scale")),
                    sampling_method=item.get("sampling_method", params.get("sampling_method")),
                    sigmas=item.get("sigmas", params.get("sigmas")),
                    extra_args=list(item.get("extra_args", []) or params.get("extra_args", []) or []),
                    arco=item.get("arco", "fg"),
                    nombre=item.get("nombre", char_key),
                    titulo=item.get("titulo", f"FG · {char_key}"),
                    archivo=item.get("archivo", ""),
                    notes=item.get("notes", ""),
                )
            )

    # 2) Escenas (`images`)
    if cli.only in ("all", "scenes"):
        raw = data.get("images") or data.get("scenes") or data.get("prompts") or []
        for item in raw:
            jid = item["id"]
            if jid in seen:
                raise SystemExit(f"ID duplicado en el JSON: {jid}")
            seen.add(jid)

            params = item.get("params", {}) or {}
            is_fg = bool(
                item.get("transparent", False)
                or str(item.get("layer", "")).lower() in ("fg", "foreground", "character", "char")
                or str(item.get("kind", "")).lower() in ("fg", "foreground", "character")
            )
            jobs.append(
                RenderJob(
                    id=jid,
                    prompt=item["prompt"].strip(),
                    negative_prompt=(
                        item.get("negative_prompt", "") or params.get("negative_prompt", "")
                    ),
                    kind="fg" if is_fg else "scene",
                    transparent=is_fg,
                    seed=item.get("seed", params.get("seed", default_seed)),
                    variants=int(item.get("variants", params.get("variants", default_variants))),
                    width=item.get("width", params.get("width", default_w)),
                    height=item.get("height", params.get("height", default_h)),
                    steps=item.get("steps", params.get("steps")),
                    cfg_scale=item.get("cfg_scale", params.get("cfg_scale")),
                    sampling_method=item.get("sampling_method", params.get("sampling_method")),
                    sigmas=item.get("sigmas", params.get("sigmas")),
                    model=item.get("model", params.get("model")),
                    llm=item.get("llm", params.get("llm")),
                    vae=item.get("vae", params.get("vae")),
                    extra_args=list(item.get("extra_args", []) or params.get("extra_args", []) or []),
                    arco=item.get("arco", "fg" if is_fg else None),
                    capitulo=item.get("capitulo"),
                    escena=item.get("escena"),
                    subescena=item.get("subescena"),
                    nombre=item.get("nombre", ""),
                    titulo=item.get("titulo", ""),
                    archivo=item.get("archivo", ""),
                    notes=item.get("notes", ""),
                )
            )

    if not jobs:
        raise SystemExit("No se encontraron prompts para renderizar en el JSON.")
    return jobs


# --------------------------------------------------------------------------- #
# Resolución de parámetros y construcción del comando `sd-cli`
# --------------------------------------------------------------------------- #

def resolve_runtime_params(
    job: RenderJob,
    cli: argparse.Namespace,
    model_key: str,
    model_paths: Dict[str, Path],
    json_presets: Dict[str, Dict[str, Any]],
) -> Dict[str, Any]:
    cfg = dict(PRESETS[model_key])
    # Permitir overrides por preset desde prompts.json si existen
    for alias in (model_key, "qwen-turbo" if model_key == "qwen" else model_key):
        if alias in json_presets:
            for k, v in (json_presets[alias] or {}).items():
                # No dejar que rutas viejas Q4 del JSON pisen el modelo Q8 gestionado
                if k not in ("model", "llm", "vae"):
                    cfg[k] = v

    def pick(job_val, cli_val, key, default):
        if cli_val is not None:
            return cli_val
        if job_val is not None:
            return job_val
        return cfg.get(key, default)

    mult = int(cfg.get("dim_multiple", 32))
    raw_w = int(pick(job.width, cli.width, "width", 1024))
    raw_h = int(pick(job.height, cli.height, "height", 1024))

    model_file = cli.model if cli.model is not None else (job.model or str(model_paths["model"]))
    llm_file = cli.llm if cli.llm is not None else (job.llm or str(model_paths["llm"]))
    vae_file = cli.vae if cli.vae is not None else (job.vae or str(model_paths["vae"]))

    return {
        "model": model_file,
        "llm": llm_file,
        "vae": vae_file,
        "sigmas": pick(job.sigmas, cli.sigmas, "sigmas", None),
        "steps": int(pick(job.steps, cli.steps, "steps", 8)),
        "cfg_scale": float(pick(job.cfg_scale, cli.cfg_scale, "cfg_scale", 1.0)),
        "sampling_method": pick(job.sampling_method, cli.sampling_method, "sampling_method", "euler"),
        "width": align_up(raw_w, mult),
        "height": align_up(raw_h, mult),
        "size_flags": cfg["size_flags"],
        "rng": cfg.get("rng", "cpu"),
        "supports_negative_prompt": bool(cfg.get("supports_negative_prompt", False)),
        "native_rgba": bool(cfg.get("native_rgba", False)),
    }


def effective_prompt(job: RenderJob, model_key: str) -> str:
    if job.transparent:
        return transparency.wrap_fg_prompt(
            job.prompt,
            model_key,
            style_suffix=job.style_suffix,
            is_symbolic=job.is_symbolic,
        )
    return job.prompt


def build_command(
    job: RenderJob,
    cli: argparse.Namespace,
    model_key: str,
    model_paths: Dict[str, Path],
    json_presets: Dict[str, Dict[str, Any]],
    out_png: Path,
    threads: int,
) -> Tuple[List[str], str, int]:
    r = resolve_runtime_params(job, cli, model_key, model_paths, json_presets)
    if not r["model"]:
        raise SystemExit(f"{job.id}: falta el modelo de difusión ({model_key}).")

    seed = (
        (job.seed + job.variant - 1)
        if job.seed is not None
        else stable_seed(job.id, job.variant)
    )
    prompt_text = effective_prompt(job, model_key)

    cmd: List[str] = [cli.sd_cli]
    cmd += ["--diffusion-model", str(r["model"])]
    if r["llm"]:
        cmd += ["--llm", str(r["llm"])]
    if r["vae"]:
        cmd += ["--vae", str(r["vae"])]
    if r["sigmas"]:
        cmd += ["--sigmas", str(r["sigmas"])]
    cmd += ["--steps", str(r["steps"])]
    cmd += ["--cfg-scale", str(r["cfg_scale"])]
    cmd += ["--sampling-method", str(r["sampling_method"])]

    sf = r["size_flags"]
    cmd += [sf[0], str(r["width"]), sf[1], str(r["height"])]
    cmd += ["--rng", str(r["rng"]), "--seed", str(seed)]

    if threads > 0:
        cmd += ["-t", str(threads)]
    if cli.backend and cli.backend != "auto":
        cmd += ["--backend", cli.backend]
    if cli.params_backend:
        cmd += ["--params-backend", cli.params_backend]
    if cli.offload_to_cpu:
        cmd += ["--offload-to-cpu"]
    if cli.flash_attn:
        cmd += ["--flash-attn", cli.flash_attn]
    if not cli.no_mmap:
        cmd += ["--mmap"]
    if cli.vae_tiling:
        cmd += ["--vae-tiling"]
    if model_key == "qwen" and cli.qwen_prefix_cache_type:
        cmd += ["--model-args", f"qwen_image_2_1_prefix_cache_type={cli.qwen_prefix_cache_type}"]

    # Solo pasar negative prompt si el modelo lo soporta y CFG > 1.0
    if job.negative_prompt and r["supports_negative_prompt"] and r["cfg_scale"] > 1.0:
        cmd += ["--negative-prompt", job.negative_prompt]

    if cli.extra_args:
        cmd += shlex.split(cli.extra_args)
    cmd += job.extra_args
    cmd += ["-p", prompt_text, "-o", str(out_png)]
    return cmd, prompt_text, seed


# --------------------------------------------------------------------------- #
# Ejecución de un trabajo individual
# --------------------------------------------------------------------------- #

def run_job(
    job: RenderJob,
    cli: argparse.Namespace,
    model_key: str,
    model_paths: Dict[str, Path],
    json_presets: Dict[str, Dict[str, Any]],
    model_out_dir: Path,
    threads: int,
) -> Dict[str, Any]:
    folder = job.output_folder(model_out_dir)
    stem = job.stem()
    out_png = folder / f"{stem}.png"
    out_meta = folder / f"{stem}.json"
    tmp_png = folder / f"{stem}.tmp.png"

    # Reanudable: si ya existe, verificar transparencia si es personaje FG
    if out_png.exists() and out_png.stat().st_size > 0 and not cli.overwrite:
        if job.transparent and not cli.dry_run:
            alpha_info = transparency.ensure_transparent_png(
                out_png,
                model_key,
                backend=cli.alpha_backend,
                keep_raw=cli.keep_raw_fg,
                chroma_mode=cli.chroma_mode,
                reclean=bool(cli.reclean_fg and transparency.is_minimax_model(model_key)),
            )
            return {
                "id": job.id,
                "model": model_key,
                "kind": job.kind,
                "variant": job.variant,
                "variants": job.variants,
                "status": "skipped",
                "path": str(out_png),
                "alpha": alpha_info,
            }
        return {
            "id": job.id,
            "model": model_key,
            "kind": job.kind,
            "variant": job.variant,
            "variants": job.variants,
            "status": "skipped",
            "path": str(out_png),
        }

    cmd, prompt_text, seed = build_command(
        job, cli, model_key, model_paths, json_presets, tmp_png, threads
    )
    started = time.time()
    result: Dict[str, Any] = {
        "id": job.id,
        "model": model_key,
        "kind": job.kind,
        "transparent": job.transparent,
        "variant": job.variant,
        "variants": job.variants,
        "seed": seed,
        "arco": job.arco,
        "capitulo": job.capitulo,
        "escena": job.escena,
        "subescena": job.subescena,
        "nombre": job.nombre,
        "titulo": job.titulo,
        "archivo": job.archivo,
        "prompt": prompt_text,
        "raw_prompt": job.prompt,
        "negative_prompt": job.negative_prompt,
        "command": " ".join(shlex.quote(c) for c in cmd),
        "output": str(out_png),
    }

    if cli.dry_run:
        result["status"] = "dry-run"
        return result

    folder.mkdir(parents=True, exist_ok=True)
    attempts = max(1, cli.retry + 1)
    for attempt in range(1, attempts + 1):
        if _STOP.is_set():
            result["status"] = "cancelled"
            result["seconds"] = round(time.time() - started, 2)
            return result
        try:
            proc = subprocess.run(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                timeout=cli.timeout,
                check=False,
            )
        except subprocess.TimeoutExpired:
            result["last_error"] = f"timeout a los {cli.timeout}s (intento {attempt}/{attempts})"
            log(f"TIMEOUT [{model_key}] {stem} (intento {attempt})")
            continue
        except OSError as exc:
            result["last_error"] = f"{exc} (intento {attempt}/{attempts})"
            log(f"ERROR   [{model_key}] {stem}: {exc}")
            continue

        result["returncode"] = proc.returncode
        if cli.verbose:
            result["stdout_tail"] = proc.stdout[-2000:]
            result["stderr_tail"] = proc.stderr[-2000:]

        if proc.returncode == 0 and tmp_png.exists() and tmp_png.stat().st_size > 0:
            tmp_png.replace(out_png)
            if job.transparent:
                try:
                    alpha_info = transparency.ensure_transparent_png(
                        out_png,
                        model_key,
                        backend=cli.alpha_backend,
                        keep_raw=cli.keep_raw_fg,
                        chroma_mode=cli.chroma_mode,
                    )
                    result["alpha"] = alpha_info
                except Exception as exc:
                    result["last_error"] = f"error transparencia RGBA: {exc}"
                    log(f"FALLA   [{model_key}] {stem}: {result['last_error']}")
                    continue

            result["status"] = "ok"
            result["seconds"] = round(time.time() - started, 2)
            result["bytes"] = out_png.stat().st_size
            out_meta.write_text(json.dumps(result, indent=2, ensure_ascii=False), "utf-8")
            alpha_tag = ""
            if job.transparent and "alpha" in result:
                am = result["alpha"].get("alpha_method", "?")
                tr = result["alpha"].get("transparent_ratio", 0.0) * 100
                alpha_tag = f"  [RGBA {am} {tr:.0f}% trans]"
            log(f"OK      [{model_key}] {stem}  ({human_secs(result['seconds'])}){alpha_tag}")
            return result

        tail = (proc.stderr or proc.stdout or "").strip().splitlines()
        result["last_error"] = (
            (tail[-1] if tail else f"código {proc.returncode}")
            + f" (intento {attempt}/{attempts})"
        )
        log(f"FALLA   [{model_key}] {stem}: {result['last_error']}")

    if tmp_png.exists():
        tmp_png.unlink()
    result["status"] = "failed"
    result["seconds"] = round(time.time() - started, 2)
    out_meta.write_text(json.dumps(result, indent=2, ensure_ascii=False), "utf-8")
    return result


# --------------------------------------------------------------------------- #
# Contact sheet automático por modelo
# --------------------------------------------------------------------------- #

def run_contact_sheet_for_model(
    model_key: str,
    model_out_dir: Path,
    cli: argparse.Namespace,
) -> int:
    cs_out = model_out_dir / "_contact_sheets"
    cs_argv: List[str] = [
        "--renders", str(model_out_dir),
        "--json", str(cli.json_path),
        "--out-dir", str(cs_out),
        "--title-prefix", f"Ceniza y Corona [{model_key}]",
        "--only", cli.only,
        "--missing", cli.contact_sheet_missing,
    ]
    if cli.variants is not None:
        cs_argv += ["--variants", str(cli.variants)]
    if cli.ids:
        cs_argv += ["--ids", *cli.ids]
    if cli.arco:
        cs_argv += ["--arco", *[str(a) for a in cli.arco]]

    if cli.dry_run:
        log(f"[{model_key}] DRY-RUN contact_sheet.py {' '.join(shlex.quote(a) for a in cs_argv)}")
        return 0

    log(f"[{model_key}] Generando contact sheets en {cs_out}/ ...")
    rc = contact_sheet.main(cs_argv)
    if rc != 0:
        log(f"[{model_key}] AVISO: contact_sheet.py terminó con código {rc}")
    return rc


# --------------------------------------------------------------------------- #
# Fase completa de un modelo
# --------------------------------------------------------------------------- #

def run_model_phase(
    model_key: str,
    base_jobs: List[RenderJob],
    cli: argparse.Namespace,
    json_presets: Dict[str, Dict[str, Any]],
    out_root: Path,
    models_dir: Path,
    threads: int,
    deadline: Optional[float],
) -> Tuple[int, Dict[str, Any]]:
    quant = cli.qwen_quant if model_key == "qwen" else cli.minimax_quant
    llm_var = cli.qwen_llm if model_key == "qwen" else cli.minimax_llm
    vae_var = "bf16" if model_key == "qwen" else cli.minimax_vae

    log("=" * 72)
    log(
        f"FASE MODELO: {model_key.upper()}  "
        f"(quant={quant}, llm={llm_var}, vae={vae_var}, threads={threads}, workers={cli.workers})"
    )
    log("=" * 72)

    # 1. Servicio de descarga / resolución de rutas locales
    model_paths = model_downloader.ensure_model_files(
        model_key,
        models_dir=models_dir,
        quant=quant,
        llm_variant=llm_var,
        vae_variant=vae_var,
        download=(not cli.skip_download and not cli.dry_run),
        verify_sha256=cli.verify_sha256,
        dry_run=cli.dry_run,
        hf_token=cli.hf_token,
    )

    if cli.download_only:
        return 0, {"model": model_key, "status": "downloaded"}

    # Validar que el binario sd-cli exista (salvo en dry-run)
    if not cli.dry_run and not Path(cli.sd_cli).exists():
        raise SystemExit(
            f"No se encuentra el binario sd-cli en: {cli.sd_cli}\n"
            "Compílalo o indica la ruta correcta con --sd-cli."
        )

    model_out_dir = out_root / PRESETS[model_key]["folder"]
    if not cli.dry_run:
        model_out_dir.mkdir(parents=True, exist_ok=True)

    jobs = [replace(j, model_key=model_key) for j in base_jobs]
    n_fg = len({j.id for j in jobs if j.transparent})
    n_scenes = len({j.id for j in jobs if not j.transparent})
    log(
        f"[{model_key}] {len(jobs)} imágenes ({n_fg} personajes FG transparentes + "
        f"{n_scenes} escenas) · salida en {model_out_dir}/"
    )

    if cli.dry_run:
        sample_fg = next((j for j in jobs if j.transparent), None)
        sample_sc = next((j for j in jobs if not j.transparent), None)
        for label, sample in (("FG transparente", sample_fg), ("Escena", sample_sc)):
            if sample is not None:
                res = run_job(sample, cli, model_key, model_paths, json_presets, model_out_dir, threads)
                cmd_preview = res.get("command") or f"(ya existe: {res.get('path')})"
                log(f"[{model_key}] Ejemplo comando ({label} · {sample.id}):\n  {cmd_preview}")
        if not cli.no_contact_sheet:
            run_contact_sheet_for_model(model_key, model_out_dir, cli)
        return 0, {
            "model": model_key,
            "total": len(jobs),
            "fg_prompts": n_fg,
            "scene_prompts": n_scenes,
            "counts": {"dry-run": len(jobs)},
            "out_dir": str(model_out_dir),
        }

    started = time.time()
    results: List[Dict[str, Any]] = []
    counts = {"ok": 0, "skipped": 0, "failed": 0, "cancelled": 0, "dry-run": 0}
    log_path = (
        Path(cli.log_file)
        if cli.log_file
        else model_out_dir / "batch_render.log.jsonl"
    )
    log_path.parent.mkdir(parents=True, exist_ok=True)

    with log_path.open("a", encoding="utf-8") as logf:
        with concurrent.futures.ThreadPoolExecutor(max_workers=cli.workers) as pool:
            futures = {
                pool.submit(
                    run_job, j, cli, model_key, model_paths, json_presets, model_out_dir, threads
                ): j
                for j in jobs
            }
            for fut in concurrent.futures.as_completed(futures):
                if deadline and time.time() > deadline:
                    log("Tiempo máximo (--max-runtime) alcanzado: cancelando lo pendiente.")
                    _STOP.set()
                try:
                    res = fut.result()
                except Exception as exc:  # pragma: no cover
                    j = futures[fut]
                    res = {"id": j.id, "model": model_key, "status": "failed", "last_error": repr(exc)}
                results.append(res)
                counts[res["status"]] = counts.get(res["status"], 0) + 1
                logf.write(json.dumps(res, ensure_ascii=False) + "\n")
                logf.flush()
                done = sum(counts.values())
                log(
                    f"[{model_key} {done}/{len(jobs)}] {res['status']:<8} {res['id']}"
                    + (f" v{res['variant']:02d}" if res.get("variants", 1) > 1 else "")
                )

    elapsed = time.time() - started
    summary = {
        "model": model_key,
        "quant": quant,
        "llm": llm_var,
        "vae": vae_var,
        "total": len(jobs),
        "fg_prompts": n_fg,
        "scene_prompts": n_scenes,
        "counts": counts,
        "elapsed": human_secs(elapsed),
        "out_dir": str(model_out_dir),
        "log_file": str(log_path),
        "finished_at": time.strftime("%Y-%m-%d %H:%M:%S"),
    }
    (model_out_dir / "_summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False), "utf-8"
    )
    log(f"[{model_key}] Terminado en {human_secs(elapsed)} · {counts}")

    # 2. Contact sheet automático al terminar todas las imágenes de este modelo
    if not cli.no_contact_sheet:
        run_contact_sheet_for_model(model_key, model_out_dir, cli)

    failed = [r for r in results if r["status"] == "failed"]
    if failed:
        log(f"[{model_key}] {len(failed)} fallidas (ver {log_path}). Relanza el comando para reintentar.")
    return (1 if failed else 0), summary


# --------------------------------------------------------------------------- #
# Ruta alternativa API: Nano Banana (Google AI Studio, clave AISTUDIO_API_KEY)
# --------------------------------------------------------------------------- #

def run_nanobanana_job(
    job: RenderJob,
    cli: argparse.Namespace,
    client: nanobanana_api.NanoBananaClient,
    model_out_dir: Path,
    *,
    stay_until_finish: bool = True,
    on_before_daily_sleep=None,
) -> Dict[str, Any]:
    folder = job.output_folder(model_out_dir)
    stem = job.stem()
    out_png = folder / f"{stem}.png"
    out_meta = folder / f"{stem}.json"
    tmp_png = folder / f"{stem}.tmp.png"

    if out_png.exists() and out_png.stat().st_size > 0 and not cli.overwrite:
        if job.transparent and not cli.dry_run:
            alpha_info = transparency.ensure_transparent_png(
                out_png,
                "nanobanana",
                backend=cli.alpha_backend,
                keep_raw=cli.keep_raw_fg,
            )
            logger.debug("[nanobanana] Saltando existente (FG verificado): %s", out_png)
            return {
                "id": job.id,
                "model": "nanobanana",
                "api_model": client.model_id,
                "kind": job.kind,
                "variant": job.variant,
                "variants": job.variants,
                "status": "skipped",
                "path": str(out_png),
                "alpha": alpha_info,
            }
        logger.debug("[nanobanana] Saltando existente: %s", out_png)
        return {
            "id": job.id,
            "model": "nanobanana",
            "api_model": client.model_id,
            "kind": job.kind,
            "variant": job.variant,
            "variants": job.variants,
            "status": "skipped",
            "path": str(out_png),
        }

    seed = (
        (job.seed + job.variant - 1)
        if job.seed is not None
        else stable_seed(job.id, job.variant)
    )
    prompt_text = effective_prompt(job, "nanobanana")
    width = int(cli.width if cli.width is not None else (job.width or 1024))
    height = int(cli.height if cli.height is not None else (job.height or 1024))
    aspect = nanobanana_api.map_aspect_ratio(width, height, override=cli.nanobanana_aspect)
    img_size = nanobanana_api.map_image_size(width, height, override=cli.nanobanana_size)

    started = time.time()
    result: Dict[str, Any] = {
        "id": job.id,
        "model": "nanobanana",
        "api_model": client.model_id,
        "kind": job.kind,
        "transparent": job.transparent,
        "variant": job.variant,
        "variants": job.variants,
        "seed": seed,
        "aspect_ratio": aspect,
        "image_size": img_size if client.model_id in nanobanana_api.MODELS_WITH_IMAGE_SIZE else None,
        "arco": job.arco,
        "capitulo": job.capitulo,
        "escena": job.escena,
        "subescena": job.subescena,
        "nombre": job.nombre,
        "titulo": job.titulo,
        "archivo": job.archivo,
        "prompt": prompt_text,
        "raw_prompt": job.prompt,
        "output": str(out_png),
    }

    if cli.dry_run:
        result["status"] = "dry-run"
        return result

    if _STOP.is_set():
        result["status"] = "cancelled"
        result["seconds"] = round(time.time() - started, 2)
        return result

    folder.mkdir(parents=True, exist_ok=True)
    logger.debug(
        "[nanobanana] Iniciando %s (api_model=%s, aspect=%s, size=%s, seed=%s, fg=%s)",
        stem,
        client.model_id,
        aspect,
        img_size,
        seed,
        job.transparent,
    )
    try:
        api_meta = client.generate_image(
            prompt_text,
            tmp_png,
            width=width,
            height=height,
            aspect_ratio=cli.nanobanana_aspect,
            image_size=cli.nanobanana_size,
            seed=seed,
            max_retries=cli.api_retries,
            stay_until_finish=stay_until_finish,
            max_backoff=cli.max_backoff,
            wait_on_zero_limit=cli.wait_on_zero_limit,
            env_file=Path(cli.env_file) if cli.env_file else None,
            on_before_daily_sleep=on_before_daily_sleep,
        )
    except nanobanana_api.QuotaZeroError as exc:
        if tmp_png.exists():
            tmp_png.unlink()
        _STOP.set()
        result["status"] = "quota_zero"
        result["retryable"] = True
        result["last_error"] = str(exc)
        result["seconds"] = round(time.time() - started, 2)
        out_meta.write_text(json.dumps(result, indent=2, ensure_ascii=False), "utf-8")
        logger.error("CUOTA-0 [nanobanana] %s: %s", stem, exc)
        return result
    except nanobanana_api.DailyQuotaExhaustedError as exc:
        if tmp_png.exists():
            tmp_png.unlink()
        _STOP.set()
        result["status"] = "quota_stopped"
        result["retryable"] = True
        result["last_error"] = str(exc)
        result["seconds"] = round(time.time() - started, 2)
        out_meta.write_text(json.dumps(result, indent=2, ensure_ascii=False), "utf-8")
        logger.warning("CUOTA   [nanobanana] %s: %s", stem, exc)
        return result
    except nanobanana_api.ContentBlockedError as exc:
        if tmp_png.exists():
            tmp_png.unlink()
        result["status"] = "blocked"
        result["retryable"] = False
        result["last_error"] = str(exc)
        result["seconds"] = round(time.time() - started, 2)
        out_meta.write_text(json.dumps(result, indent=2, ensure_ascii=False), "utf-8")
        logger.warning("BLOQ    [nanobanana] %s: %s", stem, exc)
        return result
    except InterruptedError:
        if tmp_png.exists():
            tmp_png.unlink()
        result["status"] = "cancelled"
        result["retryable"] = True
        result["seconds"] = round(time.time() - started, 2)
        return result
    except Exception as exc:
        if tmp_png.exists():
            tmp_png.unlink()
        result["status"] = "failed"
        result["retryable"] = True
        result["last_error"] = str(exc)
        result["seconds"] = round(time.time() - started, 2)
        out_meta.write_text(json.dumps(result, indent=2, ensure_ascii=False), "utf-8")
        logger.error("FALLA   [nanobanana] %s: %s", stem, exc)
        return result

    tmp_png.replace(out_png)
    result["api"] = api_meta

    if job.transparent:
        try:
            alpha_info = transparency.ensure_transparent_png(
                out_png,
                "nanobanana",
                backend=cli.alpha_backend,
                keep_raw=cli.keep_raw_fg,
            )
            result["alpha"] = alpha_info
        except Exception as exc:
            result["status"] = "failed"
            result["retryable"] = False
            result["last_error"] = f"error transparencia RGBA: {exc}"
            result["seconds"] = round(time.time() - started, 2)
            out_meta.write_text(json.dumps(result, indent=2, ensure_ascii=False), "utf-8")
            logger.error("FALLA   [nanobanana] %s: %s", stem, result["last_error"])
            return result

    result["status"] = "ok"
    result["seconds"] = round(time.time() - started, 2)
    result["bytes"] = out_png.stat().st_size
    out_meta.write_text(json.dumps(result, indent=2, ensure_ascii=False), "utf-8")
    alpha_tag = ""
    if job.transparent and "alpha" in result:
        am = result["alpha"].get("alpha_method", "?")
        tr = result["alpha"].get("transparent_ratio", 0.0) * 100
        alpha_tag = f"  [RGBA {am} {tr:.0f}% trans]"
    logger.info(
        "OK      [nanobanana] %s (%s) [model=%s, req_hoy=%s, rpm=%s]%s",
        stem,
        human_secs(result["seconds"]),
        client.model_id,
        api_meta.get("requests_today"),
        api_meta.get("effective_rpm"),
        alpha_tag,
    )
    return result


def run_nanobanana_phase(
    base_jobs: List[RenderJob],
    cli: argparse.Namespace,
    out_root: Path,
    deadline: Optional[float],
) -> Tuple[int, Dict[str, Any]]:
    api_model = nanobanana_api.resolve_api_model(cli.nanobanana_model)
    model_out_dir = out_root / "nanobanana"
    stay_until_finish = not cli.stop_on_daily_limit

    logger.info("=" * 72)
    logger.info(
        "FASE MODELO: NANOBANANA (Google AI Studio API) "
        "(api_model=%s, rpm=%s, rpd=%s, stay_until_finish=%s, workers=%d)",
        api_model,
        cli.rpm,
        cli.rpd,
        stay_until_finish,
        cli.workers,
    )
    logger.info("=" * 72)

    try:
        api_key, key_source = nanobanana_api.load_aistudio_api_key(
            env_file=Path(cli.env_file) if cli.env_file else None
        )
    except nanobanana_api.NanoBananaError as exc:
        raise SystemExit(str(exc)) from exc

    jobs = [replace(j, model_key="nanobanana") for j in base_jobs]
    n_fg = len({j.id for j in jobs if j.transparent})
    n_scenes = len({j.id for j in jobs if not j.transparent})

    def _is_done(job: RenderJob) -> bool:
        p = job.output_folder(model_out_dir) / f"{job.stem()}.png"
        return p.exists() and p.stat().st_size > 0

    pending_jobs = [j for j in jobs if cli.overwrite or not _is_done(j)]

    limiter = nanobanana_api.ApiRateLimiter(
        rpm=cli.rpm,
        rpd=cli.rpd,
        min_delay=cli.min_delay,
        state_path=model_out_dir / "_rate_state.json",
        model_id=api_model,
        stop_event=_STOP,
        deadline=deadline,
    )
    client = nanobanana_api.NanoBananaClient(
        api_key,
        key_source=key_source,
        model_id=api_model,
        limiter=limiter,
        timeout=cli.api_timeout,
    )

    # 1. VERIFICAR LÍMITES PRIMERO (gratuito: GET /models + :countTokens + estado RPD)
    longest_prompt = max(
        (effective_prompt(j, "nanobanana") for j in (pending_jobs or jobs)),
        key=len,
        default="",
    )
    limit_report: Optional[nanobanana_api.LimitCheckReport] = None
    if not (cli.dry_run and cli.skip_limits_check):
        logger.info("[nanobanana] Verificando clave (%s), modelo y límites en AI Studio...", key_source)
        try:
            limit_report = client.check_limits(
                sample_prompt=longest_prompt or None,
                pending_jobs=len(pending_jobs),
                stay_until_finish=stay_until_finish,
            )
        except Exception as exc:
            if cli.dry_run:
                logger.warning("[nanobanana] Dry-run sin conexión al comprobar límites: %s", exc)
            else:
                raise SystemExit(f"[nanobanana] Fallo al comprobar límites antes de crear: {exc}") from exc

    if limit_report is not None:
        rl = limit_report.rate_limits
        logger.info(
            "[nanobanana] Key=%s (%s) · Modelo=%s (%s)",
            limit_report.key_masked,
            limit_report.key_source,
            limit_report.model_id,
            limit_report.display_name,
        )
        logger.info(
            "[nanobanana] Tokens límite: in=%d / out=%d · prompt más largo=%s tokens",
            limit_report.input_token_limit,
            limit_report.output_token_limit,
            limit_report.sample_prompt_tokens,
        )
        logger.info(
            "[nanobanana] Rate limit: RPM=%s · RPD hoy (%s PT)=%d/%s · pendientes=%d",
            rl["configured_rpm"],
            rl["pacific_date"],
            rl["requests_today"],
            rl["rpd_limit"] or "ilimitado",
            len(pending_jobs),
        )
        logger.info("[nanobanana] Modelos Nano Banana disponibles: %s", ", ".join(limit_report.available_image_models))
        for w in limit_report.warnings:
            logger.warning("[nanobanana] %s", w)

        if not cli.dry_run:
            model_out_dir.mkdir(parents=True, exist_ok=True)
            (model_out_dir / "_limits_check.json").write_text(
                json.dumps(limit_report.to_dict(), indent=2, ensure_ascii=False),
                "utf-8",
            )

        if cli.check_limits:
            return 0, {
                "model": "nanobanana",
                "api_model": api_model,
                "status": "limits-checked",
                "limits": limit_report.to_dict(),
            }

        rem = rl.get("rpd_remaining")
        if rem is not None and rem <= 0 and pending_jobs and not cli.dry_run and not stay_until_finish:
            logger.warning("[nanobanana] Límite diario RPD ya agotado hoy y --stop-on-daily-limit activo.")
            return 1, {
                "model": "nanobanana",
                "api_model": api_model,
                "status": "quota_stopped",
                "limits": limit_report.to_dict(),
            }

    logger.info(
        "[nanobanana] %d imágenes (%d personajes FG transparentes + %d escenas · %d pendientes) · salida en %s/",
        len(jobs),
        n_fg,
        n_scenes,
        len(pending_jobs),
        model_out_dir,
    )

    if cli.dry_run:
        sample_fg = next((j for j in jobs if j.transparent), None)
        sample_sc = next((j for j in jobs if not j.transparent), None)
        for label, sample in (("FG transparente", sample_fg), ("Escena", sample_sc)):
            if sample is not None:
                res = run_nanobanana_job(sample, cli, client, model_out_dir, stay_until_finish=stay_until_finish)
                logger.info(
                    "[nanobanana] Ejemplo API (%s · %s): POST %s/models/%s:generateContent "
                    "aspectRatio=%s imageSize=%s seed=%s",
                    label,
                    sample.id,
                    nanobanana_api.API_BASE,
                    api_model,
                    res["aspect_ratio"],
                    res["image_size"],
                    res["seed"],
                )
                logger.debug("[nanobanana] Prompt ejemplo (%s): %s", sample.id, res["prompt"])
        if not cli.no_contact_sheet:
            run_contact_sheet_for_model("nanobanana", model_out_dir, cli)
        return 0, {
            "model": "nanobanana",
            "api_model": api_model,
            "total": len(jobs),
            "fg_prompts": n_fg,
            "scene_prompts": n_scenes,
            "counts": {"dry-run": len(jobs)},
            "out_dir": str(model_out_dir),
        }

    model_out_dir.mkdir(parents=True, exist_ok=True)
    started = time.time()
    all_results: Dict[Tuple[str, int], Dict[str, Any]] = {}
    counts: Dict[str, int] = {
        "ok": 0,
        "skipped": 0,
        "failed": 0,
        "blocked": 0,
        "cancelled": 0,
        "quota_stopped": 0,
        "quota_zero": 0,
        "dry-run": 0,
    }
    log_path = (
        Path(cli.log_file)
        if cli.log_file
        else model_out_dir / "batch_render.log.jsonl"
    )
    log_path.parent.mkdir(parents=True, exist_ok=True)

    # Callback para actualizar contact sheets antes de una espera nocturna / pausa de cuota
    _pause_lock = threading.Lock()

    def _on_before_pause() -> None:
        with _pause_lock:
            if not cli.no_contact_sheet:
                logger.info("[nanobanana] Actualizando contact sheets parciales antes de esperar...")
                run_contact_sheet_for_model("nanobanana", model_out_dir, cli)

    # Respetar concurrencia segura para API (el RateLimiter serializa el pacing entre hilos)
    api_workers = max(1, min(cli.workers, 4))
    pass_no = 0
    jobs_to_run = list(jobs)

    with log_path.open("a", encoding="utf-8") as logf:
        while jobs_to_run and not _STOP.is_set():
            pass_no += 1
            if pass_no > 1:
                logger.info(
                    "[nanobanana] Pasada %d: reintentando %d trabajo(s) pendiente(s) hasta completar...",
                    pass_no,
                    len(jobs_to_run),
                )
            retry_next_pass: List[RenderJob] = []
            with concurrent.futures.ThreadPoolExecutor(max_workers=api_workers) as pool:
                futures = {
                    pool.submit(
                        run_nanobanana_job,
                        j,
                        cli,
                        client,
                        model_out_dir,
                        stay_until_finish=stay_until_finish,
                        on_before_daily_sleep=_on_before_pause,
                    ): j
                    for j in jobs_to_run
                }
                for fut in concurrent.futures.as_completed(futures):
                    j = futures[fut]
                    if deadline and time.time() > deadline:
                        logger.warning("Tiempo máximo (--max-runtime) alcanzado: cancelando lo pendiente.")
                        _STOP.set()
                    try:
                        res = fut.result()
                    except Exception as exc:  # pragma: no cover
                        res = {
                            "id": j.id,
                            "model": "nanobanana",
                            "variant": j.variant,
                            "variants": j.variants,
                            "status": "failed",
                            "retryable": True,
                            "last_error": repr(exc),
                        }
                    all_results[(j.id, j.variant)] = res
                    logf.write(json.dumps(res, ensure_ascii=False) + "\n")
                    logf.flush()

                    if res["status"] == "failed" and res.get("retryable", False):
                        retry_next_pass.append(j)

                    done_now = sum(1 for r in all_results.values() if r["status"] in ("ok", "skipped"))
                    logger.info(
                        "[nanobanana %d/%d] %-13s %s%s",
                        done_now,
                        len(jobs),
                        res["status"],
                        res["id"],
                        f" v{res['variant']:02d}" if res.get("variants", 1) > 1 else "",
                    )

            if not stay_until_finish or not retry_next_pass or _STOP.is_set():
                break
            cooldown = min(cli.max_backoff, 15.0 * pass_no)
            logger.warning(
                "[nanobanana] Quedan %d trabajo(s) con error transitorio; esperando %.0fs antes de nueva pasada...",
                len(retry_next_pass),
                cooldown,
            )
            limiter._interruptible_sleep(cooldown)
            # Solo volver a intentar los que siguen sin PNG completo en disco
            jobs_to_run = [j for j in retry_next_pass if not _is_done(j)]

    # Recalcular conteos finales por (id, variant)
    for r in all_results.values():
        st = r["status"]
        counts[st] = counts.get(st, 0) + 1

    remaining_after = [j.id for j in jobs if not _is_done(j)]
    elapsed = time.time() - started
    summary = {
        "model": "nanobanana",
        "api_model": api_model,
        "stay_until_finish": stay_until_finish,
        "passes": pass_no,
        "total": len(jobs),
        "completed_on_disk": len(jobs) - len(remaining_after),
        "remaining_on_disk": len(remaining_after),
        "fg_prompts": n_fg,
        "scene_prompts": n_scenes,
        "counts": counts,
        "rate_limits": limiter.snapshot(),
        "elapsed": human_secs(elapsed),
        "out_dir": str(model_out_dir),
        "log_file": str(log_path),
        "finished_at": time.strftime("%Y-%m-%d %H:%M:%S"),
    }
    (model_out_dir / "_summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False), "utf-8"
    )

    if remaining_after:
        resume_info = {
            "resumable": True,
            "reason": (
                "quota_zero"
                if counts.get("quota_zero", 0) > 0
                else ("quota_stopped" if counts.get("quota_stopped", 0) > 0 else "incomplete")
            ),
            "api_model": api_model,
            "completed": len(jobs) - len(remaining_after),
            "remaining": len(remaining_after),
            "next_ids": remaining_after[:20],
            "updated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
            "hint": "Relanza el mismo comando para reanudar automáticamente desde la siguiente imagen pendiente.",
        }
        (model_out_dir / "_resume_info.json").write_text(
            json.dumps(resume_info, indent=2, ensure_ascii=False), "utf-8"
        )
        logger.warning(
            "[nanobanana] Quedaron %d/%d imágenes pendientes (causa=%s). "
            "Lo ya generado se conserva en %s/; relanza el mismo comando para reanudar.",
            len(remaining_after),
            len(jobs),
            resume_info["reason"],
            model_out_dir,
        )
    else:
        resume_file = model_out_dir / "_resume_info.json"
        if resume_file.exists():
            resume_file.unlink()
        logger.info("[nanobanana] 100%% completado en %s · %s", human_secs(elapsed), counts)

    if not cli.no_contact_sheet:
        run_contact_sheet_for_model("nanobanana", model_out_dir, cli)

    bad = [r for r in all_results.values() if r["status"] in ("failed", "quota_stopped", "quota_zero", "blocked")]
    return (1 if bad or remaining_after else 0), summary


# --------------------------------------------------------------------------- #
# CLI principal
# --------------------------------------------------------------------------- #

def duration_type(text: str) -> float:
    return parse_duration(text)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description=(
            "Renderiza por lotes todos los prompts (personajes FG transparentes + escenas) "
            "de Ceniza y Corona con sd-cli, primero con Qwen-Image-2.1-Turbo (Q8_0) "
            "y después con MiniMax-H3-Image (Q8_0), generando contact sheets al terminar cada modelo."
        ),
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )

    # Rutas por defecto listas para ejecutar `python3 batch_render.py` sin argumentos
    p.add_argument("--sd-cli", default=DEFAULT_SD_CLI, help="ruta al binario sd-cli")
    p.add_argument("--json", default=str(DEFAULT_JSON), dest="json_path",
                   help="ruta al JSON de prompts")
    p.add_argument("--out-dir", default=str(DEFAULT_OUT_DIR),
                   help="carpeta base donde se crean qwen/ y minimax/")
    p.add_argument("--models-dir", default=str(DEFAULT_MODELS_DIR),
                   help="carpeta donde el servicio descarga/lee los pesos")

    # Selección de modelos (por defecto: primero qwen, luego minimax; nanobanana solo si se pide explícitamente)
    p.add_argument(
        "--models",
        nargs="+",
        default=["qwen", "minimax"],
        choices=["qwen", "minimax", "nanobanana"],
        help="orden de modelos a ejecutar (por defecto locales: qwen luego minimax)",
    )
    p.add_argument(
        "--preset",
        default=None,
        choices=["qwen", "qwen-turbo", "minimax", "nanobanana"],
        help="atajo compatible hacia atrás para ejecutar solo un modelo",
    )

    # Cuantizaciones y servicio de descarga (Q8_0 por defecto para máxima calidad)
    p.add_argument(
        "--qwen-quant",
        default=model_downloader.DEFAULT_QUANTS["qwen"],
        choices=list(model_downloader.QWEN_DIFFUSION_SPECS.keys()),
        help="cuantización del DiT Qwen-Image-2.1-Turbo",
    )
    p.add_argument(
        "--qwen-llm",
        default=model_downloader.DEFAULT_LLM_VARIANTS["qwen"],
        choices=list(model_downloader.QWEN_LLM_SPECS.keys()),
        help="text encoder Qwen3-VL-8B",
    )
    p.add_argument(
        "--minimax-quant",
        default=model_downloader.DEFAULT_QUANTS["minimax"],
        choices=list(model_downloader.MINIMAX_DIFFUSION_SPECS.keys()),
        help="cuantización del DiT MiniMax-H3-Image",
    )
    p.add_argument(
        "--minimax-llm",
        default=model_downloader.DEFAULT_LLM_VARIANTS["minimax"],
        choices=list(model_downloader.MINIMAX_LLM_SPECS.keys()),
        help="text encoder Qwen3-VL-32B de MiniMax-H3",
    )
    p.add_argument(
        "--minimax-vae",
        default=model_downloader.DEFAULT_VAE_VARIANTS["minimax"],
        choices=list(model_downloader.MINIMAX_VAE_SPECS.keys()),
        help="VAE de MiniMax-H3-Image",
    )
    p.add_argument("--download-only", action="store_true",
                   help="solo descarga los modelos seleccionados y termina")
    p.add_argument("--skip-download", action="store_true",
                   help="no intenta descargar pesos faltantes (modo offline)")
    p.add_argument("--verify-sha256", action="store_true",
                   help="verifica SHA-256 al descargar los pesos")
    p.add_argument("--hf-token", default=None,
                   help="token opcional de Hugging Face (o env HF_TOKEN)")

    # Selección de prompts del esquema JSON
    p.add_argument("--only", choices=["all", "fg", "scenes"], default="all",
                   help="qué partes del esquema renderizar (fg=personajes transparentes, scenes=escenas)")
    p.add_argument("--ids", nargs="*", default=None, help="solo estos ids (ej. fg-eberardo a0-e1.1-s1-celda-numero-4)")
    p.add_argument("--arco", nargs="*", default=None,
                   help="solo estos arcos (fg, 0..5, 6, 6b, 6c, 7)")
    p.add_argument("--limit", type=int, default=None, help="máximo de imágenes por modelo")
    p.add_argument("--variants", type=int, default=None,
                   help="semillas por prompt (sobrescribe el JSON; 1 = sin variantes)")
    p.add_argument("--variant-index", type=int, default=None,
                   help="renderizar solo esta variante (1..N)")

    # Transparencia FG
    p.add_argument("--fg-width", type=int, default=None,
                   help="ancho específico para personajes FG (múltiplo de 32; default: width del JSON)")
    p.add_argument("--fg-height", type=int, default=None,
                   help="alto específico para personajes FG (múltiplo de 32; default: height del JSON)")
    p.add_argument("--alpha-backend", choices=["auto", "rembg", "chromakey"], default="auto",
                   help="motor de extracción alfa cuando el modelo no produce RGBA nativo")
    p.add_argument("--chroma-mode", choices=["auto", "aggressive", "standard"], default="auto",
                   help="intensidad del chroma-key VFX (auto -> aggressive solo para minimax)")
    p.add_argument("--reclean-fg", action="store_true",
                   help="re-aplicar limpieza chroma VFX (huecos verdes, despill, EdgeExtend) en FG de minimax ya existentes")
    p.add_argument("--keep-raw-fg", action="store_true",
                   help="conservar copia .raw.png antes de extraer fondo en FG")

    # Optimización CPU / sd-cli
    p.add_argument("--workers", type=int, default=1,
                   help="procesos sd-cli en paralelo (1 recomendado en CPU para MiniMax Q8_0)")
    p.add_argument("--threads", type=int, default=None,
                   help="hilos CPU por proceso sd-cli (default: núcleos físicos / workers)")
    p.add_argument("--backend", default="auto",
                   help="backend de ejecución de sd-cli (p. ej. auto, cpu, cuda0)")
    p.add_argument("--params-backend", default=None,
                   help="colocación de pesos de sd-cli (p. ej. te=disk para poca RAM)")
    p.add_argument("--offload-to-cpu", action="store_true",
                   help="añadir --offload-to-cpu (útil en sistemas con GPU de poca VRAM)")
    p.add_argument("--flash-attn", default="auto",
                   help="modo --flash-attn de sd-cli (auto activa FA en CPU sin probe)")
    p.add_argument("--no-mmap", action="store_true",
                   help="desactivar --mmap en sd-cli")
    p.add_argument("--vae-tiling", action="store_true",
                   help="activar --vae-tiling (útil para resoluciones > 2048px o poca memoria)")
    p.add_argument("--qwen-prefix-cache-type", default=None,
                   help="override opcional para qwen_image_2_1_prefix_cache_type (ej. q8_0, f16, f32)")

    # Ruta alternativa API: Nano Banana (Google AI Studio, clave AISTUDIO_API_KEY en .env)
    p.add_argument(
        "--nanobanana-model",
        "--api-model",
        "--inner-model",
        dest="nanobanana_model",
        default=None,
        help=(
            "modelo interno de Nano Banana en AI Studio "
            f"(default: {nanobanana_api.DEFAULT_API_MODEL}; "
            "alias: 2.1, flash, flash-lite, lite, pro, 2.5 o ID gemini-...)"
        ),
    )
    p.add_argument("--nanobanana-size", default="auto", choices=["auto", "1K", "2K", "4K"],
                   help="imageConfig.imageSize para Nano Banana")
    p.add_argument("--nanobanana-aspect", default="auto",
                   help="imageConfig.aspectRatio para Nano Banana (auto o 1:1, 16:9, 3:4, ...)")
    p.add_argument("--env-file", default=None,
                   help="ruta al archivo .env con AISTUDIO_API_KEY (default: autodetección .env)")
    p.add_argument("--rpm", type=float, default=10.0,
                   help="límite de peticiones/imágenes por minuto para Nano Banana API")
    p.add_argument("--rpd", type=int, default=1000,
                   help="límite diario de peticiones (RPD, reinicio medianoche PT; 0 = sin tope local)")
    p.add_argument("--min-delay", type=float, default=0.0,
                   help="espera mínima adicional en segundos entre llamadas a la API")
    p.add_argument(
        "--stay-until-finish",
        action="store_true",
        default=True,
        help="permanece ejecutándose hasta terminar todas las imágenes (espera reinicio diario PT y reintenta 429/5xx)",
    )
    p.add_argument(
        "--stop-on-daily-limit",
        action="store_true",
        help="detiene el proceso al alcanzar RPD diario en vez de esperar hasta medianoche PT",
    )
    p.add_argument(
        "--wait-on-zero-limit",
        type=float,
        default=0.0,
        help="si >0, ante cuota 0 (limit: 0) espera N segundos y recarga .env en bucle en vez de salir para reanudar manual",
    )
    p.add_argument(
        "--max-backoff",
        type=float,
        default=300.0,
        help="espera máxima (s) por backoff exponencial ante 429/5xx/red",
    )
    p.add_argument("--check-limits", action="store_true",
                   help="con --model nanobanana: comprueba clave, modelo y límites y termina sin crear imágenes")
    p.add_argument("--skip-limits-check", action="store_true",
                   help="solo en --dry-run offline: omite la llamada de verificación de límites")
    p.add_argument("--api-timeout", type=int, default=180, help="timeout HTTP por imagen en Nano Banana API (s)")
    p.add_argument("--api-retries", type=int, default=5,
                   help="reintentos ante 429/5xx cuando --stop-on-daily-limit desactiva el modo infinito")

    # Overrides manuales de muestreo / pesos (o selector explícito `--model nanobanana`)
    p.add_argument(
        "--model",
        default=None,
        help=(
            "usa `--model nanobanana` (o `nanobanana:flash`, `nanobanana:pro`, `nanobanana:lite`, "
            "`nanobanana:2.1`) para API AI Studio, o una ruta .gguf local para sd-cli"
        ),
    )
    p.add_argument("--diffusion-model", dest="diffusion_model", default=None,
                   help="ruta manual explícita al diffusion-model local de sd-cli")
    p.add_argument("--llm", default=None, help="ruta manual a llm; vacío para omitir")
    p.add_argument("--vae", default=None, help="ruta manual a vae")
    p.add_argument("--sigmas", default=None, help="override de tabla de sigmas")
    p.add_argument("--steps", type=int, default=None)
    p.add_argument("--cfg-scale", type=float, default=None)
    p.add_argument("--sampling-method", default=None)
    p.add_argument("--width", type=int, default=None)
    p.add_argument("--height", type=int, default=None)
    p.add_argument("--seed", type=int, default=None, help="semilla fija para todas las imágenes")
    p.add_argument("--extra-args", default="", help="argumentos extra para sd-cli")

    # Contact sheet automático
    p.add_argument("--no-contact-sheet", action="store_true",
                   help="no ejecutar contact_sheet.py tras terminar cada modelo")
    p.add_argument("--contact-sheet-missing", choices=["placeholder", "skip"], default="placeholder",
                   help="modo --missing al invocar contact_sheet.py")

    # Comportamiento del lote
    p.add_argument("--timeout", type=int, default=3600, help="timeout por imagen (s)")
    p.add_argument("--retry", type=int, default=1, help="reintentos por imagen")
    p.add_argument("--overwrite", action="store_true", help="volver a renderizar lo existente")
    p.add_argument("--dry-run", action="store_true",
                   help="mostrar plan de descarga, comandos y contact sheet sin ejecutar nada")
    p.add_argument("--verbose", action="store_true", help="guardar stdout/stderr de sd-cli en el .json")
    p.add_argument("--shuffle", action="store_true", help="orden aleatorio del lote")
    p.add_argument("--max-runtime", type=duration_type, default=None,
                   help="detenerse limpiamente tras este tiempo total (ej.: 8h, 2d)")
    p.add_argument("--log-file", default=None,
                   help="ruta JSONL global de resultados (default: <out-dir>/<modelo>/batch_render.log.jsonl)")
    p.add_argument("--log-level", default="DEBUG", choices=["DEBUG", "INFO", "WARNING", "ERROR"],
                   help="nivel estándar de logging (por defecto DEBUG)")
    p.add_argument("--log-output", default=None,
                   help="archivo opcional donde duplicar el log de texto (además de stdout/nohup)")

    return p


def main(argv: Optional[List[str]] = None) -> int:
    p = build_parser()
    cli = p.parse_args(argv)
    setup_logging(level_name=cli.log_level, log_output=cli.log_output)
    _STOP.clear()

    # Resolver orden de modelos (preservando orden y sin duplicados).
    # Ruta explícita API: `--model nanobanana` (o alias Nano Banana) activa solo el flujo API.
    if nanobanana_api.is_nanobanana_selector(cli.model):
        if not cli.nanobanana_model:
            cli.nanobanana_model = nanobanana_api.resolve_api_model(cli.model)
        cli.model = cli.diffusion_model
        model_order = ["nanobanana"]
    elif cli.preset:
        preset_low = cli.preset.strip().lower()
        model_order = (
            ["nanobanana"]
            if preset_low == "nanobanana"
            else [model_downloader.normalize_model_key(cli.preset)]
        )
    else:
        if cli.diffusion_model and not cli.model:
            cli.model = cli.diffusion_model
        model_order = []
        for m in cli.models:
            mk = "nanobanana" if m.strip().lower() == "nanobanana" else model_downloader.normalize_model_key(m)
            if mk not in model_order:
                model_order.append(mk)

    if not cli.nanobanana_model:
        cli.nanobanana_model = nanobanana_api.DEFAULT_API_MODEL

    # Calcular hilos óptimos por worker (núcleos físicos / workers)
    phys_cores = detect_physical_cores()
    workers = max(1, cli.workers)
    cli.workers = workers
    threads = cli.threads if cli.threads is not None else max(1, phys_cores // workers)

    # Leer esquema completo de prompts.json
    json_path = Path(cli.json_path)
    data = json.loads(json_path.read_text("utf-8"))
    json_presets = data.get("presets", {}) or {}

    base_jobs = build_jobs(data, cli)
    if cli.seed is not None:
        for j in base_jobs:
            j.seed = cli.seed
    if cli.ids:
        wanted = set(cli.ids)
        base_jobs = [j for j in base_jobs if j.id in wanted or j.char_key in wanted]
    if cli.arco:
        wanted_arcos = {str(a).lower() for a in cli.arco}
        base_jobs = [j for j in base_jobs if str(j.arco).lower() in wanted_arcos]

    # Expandir variantes
    if cli.variants is not None:
        for j in base_jobs:
            j.variants = max(1, cli.variants)
    expanded: List[RenderJob] = []
    for j in base_jobs:
        if j.variants <= 1:
            expanded.append(j)
        else:
            expanded.extend(replace(j, variant=k) for k in range(1, j.variants + 1))
    base_jobs = expanded
    if cli.variant_index is not None:
        base_jobs = [j for j in base_jobs if j.variant == cli.variant_index]

    if cli.shuffle:
        import random
        random.Random(42).shuffle(base_jobs)
    if cli.limit:
        base_jobs = base_jobs[: cli.limit]

    out_root = Path(cli.out_dir)
    models_dir = Path(cli.models_dir)

    log(
        f"Ceniza y Corona · modelos={model_order} · "
        f"{len(base_jobs)} imágenes/modelo · CPU cores físicos={phys_cores} · "
        f"workers={workers} · threads/worker={threads}"
    )

    if not base_jobs and not cli.download_only:
        log("Nada que hacer con los filtros indicados.")
        return 0

    def _sig_handler(signum, frame):  # noqa: ARG001
        log("Señal recibida: cancelando lo pendiente (lo ya renderizado se conserva).")
        _STOP.set()

    signal.signal(signal.SIGINT, _sig_handler)
    signal.signal(signal.SIGTERM, _sig_handler)

    started = time.time()
    deadline = started + cli.max_runtime if cli.max_runtime else None
    overall_rc = 0
    phase_summaries: List[Dict[str, Any]] = []

    for model_key in model_order:
        if _STOP.is_set():
            log(f"Omitiendo fase {model_key} por detención solicitada.")
            break
        if model_key == "nanobanana":
            rc, summary = run_nanobanana_phase(
                base_jobs,
                cli,
                out_root,
                deadline,
            )
        else:
            rc, summary = run_model_phase(
                model_key,
                base_jobs,
                cli,
                json_presets,
                out_root,
                models_dir,
                threads,
                deadline,
            )
        phase_summaries.append(summary)
        if rc != 0:
            overall_rc = 1

    if not cli.dry_run and not cli.download_only and not cli.check_limits:
        out_root.mkdir(parents=True, exist_ok=True)
        (out_root / "_batch_summary.json").write_text(
            json.dumps(
                {
                    "models": model_order,
                    "elapsed": human_secs(time.time() - started),
                    "phases": phase_summaries,
                    "finished_at": time.strftime("%Y-%m-%d %H:%M:%S"),
                },
                indent=2,
                ensure_ascii=False,
            ),
            "utf-8",
        )

    log(f"Proceso completo finalizado en {human_secs(time.time() - started)}.")
    return overall_rc


if __name__ == "__main__":
    sys.exit(main())
