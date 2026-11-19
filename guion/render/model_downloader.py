#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
model_downloader.py — Servicio de descarga y verificación de pesos Hugging Face
para Qwen-Image-2.1-Turbo (Q8_0 por defecto) y MiniMax-H3-Image (Q8_0 por defecto).

Descarga directamente a `models/<modelo>/` con soporte de reanudación HTTP (`Range`),
archivos temporales `.part`, reintentos, verificación de tamaño / SHA-256 y aviso
de espacio en disco, sin duplicar archivos en la caché de Hugging Face.

Repositorios oficiales / cuantizados:
  * qwen:
      - abenzerps/Qwen-Image-2.1-Turbo-Quantized
        (cuantizado de Qwen/Qwen-Image-2.1-Turbo)
  * minimax:
      - unsloth/MiniMax-H3-Image-GGUF
        (cuantizado de MiniMaxAI/MiniMax-H3-Image)
      - unsloth/MiniMax-H3-GGUF (text encoder Qwen3-VL-32B GGUF)
      - MiniMaxAI/MiniMax-H3-Image (VAE oficial FP32)
      - Comfy-Org/MiniMax-H3-Image (alternativas opcionales INT8 / VAE FP16)

Ejemplos
--------
# Comprobar estado, URLs y espacio necesario (NO descarga nada)
python3 model_downloader.py --check

# Simular qué descargaría para ambos modelos en Q8_0 (NO descarga nada)
python3 model_downloader.py --dry-run

# Descargar pesos Q8_0 de ambos modelos (qwen primero, luego minimax)
python3 model_downloader.py --models qwen minimax

# Descargar solo Qwen Q8_0 y verificar SHA-256
python3 model_downloader.py --models qwen --verify-sha256
"""

from __future__ import annotations

import argparse
import hashlib
import logging
import os
import shutil
import sys
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple

logger = logging.getLogger("model_downloader")

try:
    import requests  # type: ignore
except ImportError:  # pragma: no cover
    requests = None  # fallback a urllib


SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_MODELS_DIR = SCRIPT_DIR / "models"
HF_BASE_URL = "https://huggingface.co"

DEFAULT_QUANTS: Dict[str, str] = {
    "qwen": "Q8_0",
    "minimax": "Q8_0",
}

DEFAULT_LLM_VARIANTS: Dict[str, str] = {
    "qwen": "int8_convrot",
    "minimax": "Q4_K_M",
}

DEFAULT_VAE_VARIANTS: Dict[str, str] = {
    "qwen": "bf16",
    "minimax": "fp32",
}


@dataclass(frozen=True)
class ModelFileSpec:
    """Descripción exacta de un archivo remoto en Hugging Face."""

    role: str          # "model" | "llm" | "vae"
    repo_id: str       # p. ej. "abenzerps/Qwen-Image-2.1-Turbo-Quantized"
    remote_path: str   # ruta dentro del repo HF
    local_name: str    # nombre final dentro de models/<model_key>/
    size_bytes: int    # tamaño exacto en bytes (0 si desconocido)
    sha256: str = ""   # SHA-256 LFS exacto si está verificado

    @property
    def url(self) -> str:
        return f"{HF_BASE_URL}/{self.repo_id}/resolve/main/{self.remote_path}"


# --------------------------------------------------------------------------- #
# Catálogo verificado contra Hugging Face API y SHA256SUMS
# --------------------------------------------------------------------------- #

QWEN_DIFFUSION_SPECS: Dict[str, ModelFileSpec] = {
    "Q8_0": ModelFileSpec(
        role="model",
        repo_id="abenzerps/Qwen-Image-2.1-Turbo-Quantized",
        remote_path="qwen-image-2.1-turbo-Q8_0.gguf",
        local_name="qwen-image-2.1-turbo-Q8_0.gguf",
        size_bytes=7_687_189_664,
        sha256="f81cc9c5220af9f5e2651a61f5cce9213125023c0eda806ef7e340bcb3e03f7b",
    ),
    "Q6_K": ModelFileSpec(
        role="model",
        repo_id="abenzerps/Qwen-Image-2.1-Turbo-Quantized",
        remote_path="qwen-image-2.1-turbo-Q6_K.gguf",
        local_name="qwen-image-2.1-turbo-Q6_K.gguf",
        size_bytes=6_291_535_008,
        sha256="4af2964e810230db05edc647507880015df253f820c9240ebb3b871ef219e402",
    ),
    "Q5_K_M": ModelFileSpec(
        role="model",
        repo_id="abenzerps/Qwen-Image-2.1-Turbo-Quantized",
        remote_path="qwen-image-2.1-turbo-Q5_K_M.gguf",
        local_name="qwen-image-2.1-turbo-Q5_K_M.gguf",
        size_bytes=5_354_108_064,
        sha256="138ed6a8853b1839ff9272942930d83ae093fc9de41260d5468d10b44035c01d",
    ),
    "Q4_K_M": ModelFileSpec(
        role="model",
        repo_id="abenzerps/Qwen-Image-2.1-Turbo-Quantized",
        remote_path="qwen-image-2.1-turbo-Q4_K_M.gguf",
        local_name="qwen-image-2.1-turbo-Q4_K_M.gguf",
        size_bytes=4_424_021_152,
        sha256="d28bd7607b3096b1348c77df4e82f3e0d39fcfafc68d23cbb8a8ee15bbb20746",
    ),
    "Q4_0": ModelFileSpec(
        role="model",
        repo_id="abenzerps/Qwen-Image-2.1-Turbo-Quantized",
        remote_path="qwen-image-2.1-turbo-Q4_0.gguf",
        local_name="qwen-image-2.1-turbo-Q4_0.gguf",
        size_bytes=4_134_614_176,
        sha256="b07cd52d7dd26e5e1934ec65fdc9e66501660c73ef058e996d4d7396480a28ed",
    ),
    "fp8": ModelFileSpec(
        role="model",
        repo_id="abenzerps/Qwen-Image-2.1-Turbo-Quantized",
        remote_path="qwen-image-2.1-turbo-fp8.safetensors",
        local_name="qwen-image-2.1-turbo-fp8.safetensors",
        size_bytes=7_133_546_412,
        sha256="91c94b061a3fdd6271d59b9062149d98a0664d9445735b32a57fe91d83f43a79",
    ),
    "int8_convrot": ModelFileSpec(
        role="model",
        repo_id="abenzerps/Qwen-Image-2.1-Turbo-Quantized",
        remote_path="qwen-image-2.1-turbo-int8_convrot.safetensors",
        local_name="qwen-image-2.1-turbo-int8_convrot.safetensors",
        size_bytes=7_256_796_856,
        sha256="6905b479daea0d7648cd102a21b6eb4d5bdecc0bc80ea6d9059b7998f1e9ac0d",
    ),
}

QWEN_LLM_SPECS: Dict[str, ModelFileSpec] = {
    "int8_convrot": ModelFileSpec(
        role="llm",
        repo_id="abenzerps/Qwen-Image-2.1-Turbo-Quantized",
        remote_path="text_encoders/qwen3vl_8b_int8_convrot.safetensors",
        local_name="qwen3vl_8b_int8_convrot.safetensors",
        size_bytes=9_350_798_360,
        sha256="8bfd0f6e12abf2d2d697ecc888e5e90b0d6741d6708f05799f53afa560452e8f",
    ),
    "bf16": ModelFileSpec(
        role="llm",
        repo_id="abenzerps/Qwen-Image-2.1-Turbo-Quantized",
        remote_path="text_encoders/qwen3vl_8b_bf16.safetensors",
        local_name="qwen3vl_8b_bf16.safetensors",
        size_bytes=17_534_334_616,
        sha256="68bdc82bc1b66851162ae656225e7e2068166b603db19bd5d5a3b90eb12669a9",
    ),
}

QWEN_VAE_SPECS: Dict[str, ModelFileSpec] = {
    "bf16": ModelFileSpec(
        role="vae",
        repo_id="abenzerps/Qwen-Image-2.1-Turbo-Quantized",
        remote_path="vae/qwen_image_2.1_vae_bf16.safetensors",
        local_name="qwen_image_2.1_vae_bf16.safetensors",
        size_bytes=675_509_688,
        sha256="bb21f7473051e1ac368515dd3f2e15cd44d7a11748ee8823e1ddca3e4876b7c9",
    ),
}

MINIMAX_DIFFUSION_SPECS: Dict[str, ModelFileSpec] = {
    "Q8_0": ModelFileSpec(
        role="model",
        repo_id="unsloth/MiniMax-H3-Image-GGUF",
        remote_path="minimax_h3_image_pruned-Q8_0.gguf",
        local_name="minimax_h3_image_pruned-Q8_0.gguf",
        size_bytes=22_026_760_928,
        sha256="ff5ed88d968e9fc3c3352101592ba83f963879ae3118ce9ab9eb7946aad70255",
    ),
    "UD-Q6_K_XL": ModelFileSpec(
        role="model",
        repo_id="unsloth/MiniMax-H3-Image-GGUF",
        remote_path="minimax_h3_image_pruned-UD-Q6_K_XL.gguf",
        local_name="minimax_h3_image_pruned-UD-Q6_K_XL.gguf",
        size_bytes=17_584_980_704,
        sha256="5903927049bc8f9b04c573d04ad70301031272b6dcd2c4da6f279866889e1b88",
    ),
    "Q6_K": ModelFileSpec(
        role="model",
        repo_id="unsloth/MiniMax-H3-Image-GGUF",
        remote_path="minimax_h3_image_pruned-Q6_K.gguf",
        local_name="minimax_h3_image_pruned-Q6_K.gguf",
        size_bytes=16_595_710_688,
        sha256="c172b2caadb855cf6c9f5eaf74fbaec89df4be0c3ae4545d07bae4ee67c1e6bc",
    ),
    "UD-Q5_K_XL": ModelFileSpec(
        role="model",
        repo_id="unsloth/MiniMax-H3-Image-GGUF",
        remote_path="minimax_h3_image_pruned-UD-Q5_K_XL.gguf",
        local_name="minimax_h3_image_pruned-UD-Q5_K_XL.gguf",
        size_bytes=15_472_470_752,
        sha256="a9aff4bf769394644968ce50f3b0405578049ee9ad3416ff1117a00c2a48a15f",
    ),
    "Q5_K_M": ModelFileSpec(
        role="model",
        repo_id="unsloth/MiniMax-H3-Image-GGUF",
        remote_path="minimax_h3_image_pruned-Q5_K_M.gguf",
        local_name="minimax_h3_image_pruned-Q5_K_M.gguf",
        size_bytes=14_599_107_296,
        sha256="356b59a267c10bcb11c3379ade194ab4589749fb4ff3b341dc69382bded2ba89",
    ),
    "UD-Q4_K_XL": ModelFileSpec(
        role="model",
        repo_id="unsloth/MiniMax-H3-Image-GGUF",
        remote_path="minimax_h3_image_pruned-UD-Q4_K_XL.gguf",
        local_name="minimax_h3_image_pruned-UD-Q4_K_XL.gguf",
        size_bytes=13_607_428_832,
        sha256="90616d8cef7d4c234485c17ba63db85db1cbe38f50400e66e704060c2494ffdd",
    ),
    "Q4_K_M": ModelFileSpec(
        role="model",
        repo_id="unsloth/MiniMax-H3-Image-GGUF",
        remote_path="minimax_h3_image_pruned-Q4_K_M.gguf",
        local_name="minimax_h3_image_pruned-Q4_K_M.gguf",
        size_bytes=12_721_119_968,
        sha256="ef784687ff25a974191d00f941388060ef971286fbd2e98b2769fa78c8d599a8",
    ),
    "UD-Q3_K_XL": ModelFileSpec(
        role="model",
        repo_id="unsloth/MiniMax-H3-Image-GGUF",
        remote_path="minimax_h3_image_pruned-UD-Q3_K_XL.gguf",
        local_name="minimax_h3_image_pruned-UD-Q3_K_XL.gguf",
        size_bytes=11_359_142_624,
        sha256="e923fb3d847b62d856f2d6bf12c98e46860f6721516b641889c4b841849defe0",
    ),
    "Q3_K_M": ModelFileSpec(
        role="model",
        repo_id="unsloth/MiniMax-H3-Image-GGUF",
        remote_path="minimax_h3_image_pruned-Q3_K_M.gguf",
        local_name="minimax_h3_image_pruned-Q3_K_M.gguf",
        size_bytes=10_422_256_352,
        sha256="2cbe351de01d3d5b25155213eb58cc75f95efe9d56af2126df6c8038f65dc008",
    ),
    "UD-Q2_K_XL": ModelFileSpec(
        role="model",
        repo_id="unsloth/MiniMax-H3-Image-GGUF",
        remote_path="minimax_h3_image_pruned-UD-Q2_K_XL.gguf",
        local_name="minimax_h3_image_pruned-UD-Q2_K_XL.gguf",
        size_bytes=8_676_733_664,
        sha256="7eb16a32413d3bacb0e795f245ae68a8c3efff35debb7e74b4c13ba744eb8f5d",
    ),
    "Q2_K": ModelFileSpec(
        role="model",
        repo_id="unsloth/MiniMax-H3-Image-GGUF",
        remote_path="minimax_h3_image_pruned-Q2_K.gguf",
        local_name="minimax_h3_image_pruned-Q2_K.gguf",
        size_bytes=7_748_879_072,
        sha256="065a0b10a42736584c0c235c50bdb007380fbbb2de9e6a8cf6d5132872d42c4b",
    ),
}

MINIMAX_LLM_SPECS: Dict[str, ModelFileSpec] = {
    "Q4_K_M": ModelFileSpec(
        role="llm",
        repo_id="unsloth/MiniMax-H3-GGUF",
        remote_path="qwen3vl_32b_minimax_h3-Q4_K_M.gguf",
        local_name="qwen3vl_32b_minimax_h3-Q4_K_M.gguf",
        size_bytes=18_218_065_024,
        sha256="11e6efe70a57ce7f4838c47bdbd1a1c4b8ce10e2b7747f1b065990b70f4b05fc",
    ),
    "Q2_K_M": ModelFileSpec(
        role="llm",
        repo_id="unsloth/MiniMax-H3-GGUF",
        remote_path="qwen3vl_32b_minimax_h3-Q2_K_M.gguf",
        local_name="qwen3vl_32b_minimax_h3-Q2_K_M.gguf",
        size_bytes=13_102_161_024,
        sha256="a8ccadccd57ef34c838ffb8a7da8368bb554721b2760274a1d3b0df63960b997",
    ),
    "int8_convrot": ModelFileSpec(
        role="llm",
        repo_id="Comfy-Org/MiniMax-H3-Image",
        remote_path="text_encoders/qwen3vl_32b_minimax_h3_int8_convrot.safetensors",
        local_name="qwen3vl_32b_minimax_h3_int8_convrot.safetensors",
        size_bytes=27_141_342_152,
        sha256="bc2ced0fbea64757fa9acddccfc0b3f4819d1dcf1da6c124d690d368be283923",
    ),
}

MINIMAX_VAE_SPECS: Dict[str, ModelFileSpec] = {
    "fp32": ModelFileSpec(
        role="vae",
        repo_id="MiniMaxAI/MiniMax-H3-Image",
        remote_path="vae/diffusion_pytorch_model.safetensors",
        local_name="diffusion_pytorch_model.safetensors",
        size_bytes=2_336_964_672,
        sha256="a7c8bb1e181865e7cf87c29d3d6bc728d944ce4862b92d0e1cbdcc36b3b180b2",
    ),
    "fp16": ModelFileSpec(
        role="vae",
        repo_id="Comfy-Org/MiniMax-H3-Image",
        remote_path="vae/minimax_h3_image_vae_fp16.safetensors",
        local_name="minimax_h3_image_vae_fp16.safetensors",
        size_bytes=1_168_505_312,
        sha256="d80e9c2e5cfc9844869961ff5a58c9a9e52182df6bfb30b26018dd7f348721af",
    ),
}

CATALOG: Dict[str, Dict[str, Dict[str, ModelFileSpec]]] = {
    "qwen": {
        "model": QWEN_DIFFUSION_SPECS,
        "llm": QWEN_LLM_SPECS,
        "vae": QWEN_VAE_SPECS,
    },
    "minimax": {
        "model": MINIMAX_DIFFUSION_SPECS,
        "llm": MINIMAX_LLM_SPECS,
        "vae": MINIMAX_VAE_SPECS,
    },
}


def normalize_model_key(name: str) -> str:
    key = name.strip().lower()
    if key in ("qwen", "qwen-turbo", "qwen-image-2.1-turbo"):
        return "qwen"
    if key in ("minimax", "minimax-h3", "minimax-h3-image"):
        return "minimax"
    raise ValueError(f"Modelo desconocido: {name!r} (válidos: qwen, minimax)")


def human_bytes(num_bytes: int) -> str:
    value = float(num_bytes)
    for unit in ("B", "KiB", "MiB", "GiB", "TiB"):
        if value < 1024.0 or unit == "TiB":
            return f"{value:.2f} {unit}"
        value /= 1024.0
    return f"{num_bytes} B"


def resolve_model_specs(
    model_key: str,
    quant: Optional[str] = None,
    llm_variant: Optional[str] = None,
    vae_variant: Optional[str] = None,
) -> Dict[str, ModelFileSpec]:
    """Devuelve el diccionario {role: ModelFileSpec} para el modelo solicitado."""
    mk = normalize_model_key(model_key)
    q = quant or DEFAULT_QUANTS[mk]
    lv = llm_variant or DEFAULT_LLM_VARIANTS[mk]
    vv = vae_variant or DEFAULT_VAE_VARIANTS[mk]

    cat = CATALOG[mk]
    if q not in cat["model"]:
        raise ValueError(
            f"{mk}: quant {q!r} no disponible. Opciones: {', '.join(cat['model'])}"
        )
    if lv not in cat["llm"]:
        raise ValueError(
            f"{mk}: llm {lv!r} no disponible. Opciones: {', '.join(cat['llm'])}"
        )
    if vv not in cat["vae"]:
        raise ValueError(
            f"{mk}: vae {vv!r} no disponible. Opciones: {', '.join(cat['vae'])}"
        )

    return {
        "model": cat["model"][q],
        "llm": cat["llm"][lv],
        "vae": cat["vae"][vv],
    }


def model_file_paths(
    model_key: str,
    models_dir: Path = DEFAULT_MODELS_DIR,
    quant: Optional[str] = None,
    llm_variant: Optional[str] = None,
    vae_variant: Optional[str] = None,
) -> Dict[str, Path]:
    """Rutas locales esperadas para {model, llm, vae} de un modelo."""
    mk = normalize_model_key(model_key)
    specs = resolve_model_specs(mk, quant=quant, llm_variant=llm_variant, vae_variant=vae_variant)
    base = Path(models_dir) / mk
    return {role: base / spec.local_name for role, spec in specs.items()}


def compute_sha256(path: Path, chunk_size: int = 8 * 1024 * 1024) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        while True:
            chunk = f.read(chunk_size)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def is_file_complete(path: Path, spec: ModelFileSpec, verify_sha256: bool = False) -> bool:
    if not path.exists() or not path.is_file():
        return False
    size = path.stat().st_size
    if size <= 0:
        return False
    if spec.size_bytes and size != spec.size_bytes:
        return False
    if verify_sha256 and spec.sha256:
        return compute_sha256(path).lower() == spec.sha256.lower()
    return True


def _build_headers(offset: int, hf_token: Optional[str]) -> Dict[str, str]:
    headers = {
        "User-Agent": "visual-novel-ai-batch-render/2.0",
    }
    if hf_token:
        headers["Authorization"] = f"Bearer {hf_token}"
    if offset > 0:
        headers["Range"] = f"bytes={offset}-"
    return headers


def _print_progress(label: str, downloaded: int, total: int, started: float, initial: int) -> None:
    elapsed = max(0.001, time.time() - started)
    speed = max(0.0, (downloaded - initial) / elapsed)
    if total > 0:
        pct = min(100.0, downloaded * 100.0 / total)
        rem = max(0, total - downloaded)
        eta = f"{int(rem / speed)}s" if speed > 0 else "?"
        msg = (
            f"\r  {label}: {pct:5.1f}% "
            f"({human_bytes(downloaded)} / {human_bytes(total)}) "
            f"· {human_bytes(int(speed))}/s · ETA {eta}   "
        )
    else:
        msg = f"\r  {label}: {human_bytes(downloaded)} · {human_bytes(int(speed))}/s   "
    sys.stdout.write(msg)
    sys.stdout.flush()


def download_file(
    spec: ModelFileSpec,
    dest: Path,
    *,
    hf_token: Optional[str] = None,
    verify_sha256: bool = False,
    retries: int = 5,
    timeout: int = 60,
    chunk_size: int = 4 * 1024 * 1024,
) -> Path:
    """Descarga un archivo de Hugging Face con reanudación (.part) y reintentos."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    if is_file_complete(dest, spec, verify_sha256=verify_sha256):
        logger.info("OK existente: %s (%s)", dest, human_bytes(dest.stat().st_size))
        return dest

    part = dest.with_name(dest.name + ".part")
    token = hf_token or os.environ.get("HF_TOKEN") or os.environ.get("HUGGING_FACE_HUB_TOKEN")

    for attempt in range(1, max(1, retries) + 1):
        offset = part.stat().st_size if part.exists() else 0
        if spec.size_bytes and offset > spec.size_bytes:
            part.unlink()
            offset = 0
        if spec.size_bytes and offset == spec.size_bytes:
            break

        headers = _build_headers(offset, token)
        started = time.time()
        last_print = 0.0
        logger.info(
            "Descargando %s/%s -> %s (intento %d/%d, desde %s)",
            spec.repo_id,
            spec.remote_path,
            dest.name,
            attempt,
            retries,
            human_bytes(offset),
        )

        try:
            if requests is not None:
                with requests.get(
                    spec.url,
                    headers=headers,
                    stream=True,
                    allow_redirects=True,
                    timeout=timeout,
                ) as resp:
                    if resp.status_code == 416 and spec.size_bytes and offset == spec.size_bytes:
                        break
                    resp.raise_for_status()
                    # Si el servidor ignoró Range y devolvió 200, empezamos desde cero.
                    if resp.status_code == 200 and offset > 0:
                        offset = 0
                        mode = "wb"
                    else:
                        mode = "ab" if offset > 0 else "wb"

                    content_len = int(resp.headers.get("Content-Length", "0") or 0)
                    total = (offset + content_len) if content_len > 0 else spec.size_bytes
                    downloaded = offset
                    initial = offset

                    with part.open(mode) as fh:
                        for chunk in resp.iter_content(chunk_size=chunk_size):
                            if not chunk:
                                continue
                            fh.write(chunk)
                            downloaded += len(chunk)
                            now = time.time()
                            if now - last_print >= 0.4:
                                _print_progress(dest.name, downloaded, total, started, initial)
                                last_print = now
                    _print_progress(dest.name, downloaded, total, started, initial)
                    sys.stdout.write("\n")
                    sys.stdout.flush()
            else:
                req = urllib.request.Request(spec.url, headers=headers)
                with urllib.request.urlopen(req, timeout=timeout) as resp:
                    status = getattr(resp, "status", 200)
                    if status == 200 and offset > 0:
                        offset = 0
                        mode = "wb"
                    else:
                        mode = "ab" if offset > 0 else "wb"
                    content_len = int(resp.headers.get("Content-Length", "0") or 0)
                    total = (offset + content_len) if content_len > 0 else spec.size_bytes
                    downloaded = offset
                    initial = offset
                    with part.open(mode) as fh:
                        while True:
                            chunk = resp.read(chunk_size)
                            if not chunk:
                                break
                            fh.write(chunk)
                            downloaded += len(chunk)
                            now = time.time()
                            if now - last_print >= 0.4:
                                _print_progress(dest.name, downloaded, total, started, initial)
                                last_print = now
                    _print_progress(dest.name, downloaded, total, started, initial)
                    sys.stdout.write("\n")
                    sys.stdout.flush()

            actual_size = part.stat().st_size
            if spec.size_bytes and actual_size != spec.size_bytes:
                raise IOError(
                    f"Tamaño incompleto para {dest.name}: "
                    f"{actual_size} != {spec.size_bytes} bytes"
                )
            break
        except Exception as exc:
            sys.stdout.write("\n")
            logger.error("Error en %s (intento %d/%d): %s", dest.name, attempt, retries, exc)
            if attempt >= retries:
                raise RuntimeError(f"No se pudo descargar {spec.url}: {exc}") from exc
            time.sleep(min(30, 2 ** attempt))

    if verify_sha256 and spec.sha256:
        logger.info("Verificando SHA-256 de %s...", dest.name)
        got = compute_sha256(part)
        if got.lower() != spec.sha256.lower():
            raise RuntimeError(
                f"SHA-256 inválido para {dest.name}: esperado {spec.sha256}, obtenido {got}. "
                f"Borra {part} y reintenta."
            )
        logger.info("SHA-256 OK: %s", dest.name)

    part.replace(dest)
    logger.info("Listo: %s (%s)", dest, human_bytes(dest.stat().st_size))
    return dest


def inspect_models_status(
    model_keys: Iterable[str],
    models_dir: Path = DEFAULT_MODELS_DIR,
    quants: Optional[Dict[str, str]] = None,
    llm_variants: Optional[Dict[str, str]] = None,
    vae_variants: Optional[Dict[str, str]] = None,
) -> Tuple[List[Dict[str, object]], int, int]:
    """Devuelve (filas_estado, bytes_totales, bytes_faltantes)."""
    rows: List[Dict[str, object]] = []
    total_bytes = 0
    missing_bytes = 0
    quants = quants or {}
    llm_variants = llm_variants or {}
    vae_variants = vae_variants or {}

    for raw_key in model_keys:
        mk = normalize_model_key(raw_key)
        specs = resolve_model_specs(
            mk,
            quant=quants.get(mk),
            llm_variant=llm_variants.get(mk),
            vae_variant=vae_variants.get(mk),
        )
        base = Path(models_dir) / mk
        for role in ("model", "llm", "vae"):
            spec = specs[role]
            dest = base / spec.local_name
            part = dest.with_name(dest.name + ".part")
            complete = is_file_complete(dest, spec, verify_sha256=False)
            part_bytes = part.stat().st_size if part.exists() else 0
            total_bytes += spec.size_bytes
            if not complete:
                missing_bytes += max(0, spec.size_bytes - part_bytes)
            rows.append({
                "model_key": mk,
                "role": role,
                "spec": spec,
                "path": dest,
                "complete": complete,
                "partial_bytes": part_bytes,
            })
    return rows, total_bytes, missing_bytes


def ensure_model_files(
    model_key: str,
    models_dir: Path = DEFAULT_MODELS_DIR,
    *,
    quant: Optional[str] = None,
    llm_variant: Optional[str] = None,
    vae_variant: Optional[str] = None,
    download: bool = True,
    verify_sha256: bool = False,
    dry_run: bool = False,
    hf_token: Optional[str] = None,
    retries: int = 5,
) -> Dict[str, Path]:
    """
    Asegura que los 3 archivos (model, llm, vae) de `model_key` estén en `models_dir/<model_key>/`.
    Si `download=False` o `dry_run=True`, no descarga nada.
    """
    mk = normalize_model_key(model_key)
    specs = resolve_model_specs(mk, quant=quant, llm_variant=llm_variant, vae_variant=vae_variant)
    base = Path(models_dir) / mk
    paths = {role: base / spec.local_name for role, spec in specs.items()}

    missing = [
        (role, specs[role], paths[role])
        for role in ("model", "llm", "vae")
        if not is_file_complete(paths[role], specs[role], verify_sha256=False)
    ]

    if not missing:
        if verify_sha256:
            for role in ("model", "llm", "vae"):
                if not is_file_complete(paths[role], specs[role], verify_sha256=True):
                    raise RuntimeError(f"SHA-256 inválido para {paths[role]}")
        return paths

    needed_bytes = 0
    for _, spec, dest in missing:
        part = dest.with_name(dest.name + ".part")
        already = part.stat().st_size if part.exists() else 0
        needed_bytes += max(0, spec.size_bytes - already)

    probe_dir = base if base.exists() else Path(models_dir).parent
    probe_dir = probe_dir if probe_dir.exists() else Path(".")
    free_bytes = shutil.disk_usage(probe_dir).free

    if dry_run or not download:
        tag = "DRY-RUN" if dry_run else "SKIP-DOWNLOAD"
        logger.info(
            "%s (%s): faltarían %d archivo(s) (%s; libre en disco: %s)",
            tag,
            mk,
            len(missing),
            human_bytes(needed_bytes),
            human_bytes(free_bytes),
        )
        for role, spec, dest in missing:
            logger.debug("  - [%s] %s -> %s (%s)", role, spec.url, dest, human_bytes(spec.size_bytes))
        return paths

    if free_bytes < needed_bytes + 512 * 1024 * 1024:
        logger.warning(
            "Espacio justo para %s: faltan %s, libres %s en %s",
            mk,
            human_bytes(needed_bytes),
            human_bytes(free_bytes),
            probe_dir,
        )

    for role, spec, dest in missing:
        download_file(
            spec,
            dest,
            hf_token=hf_token,
            verify_sha256=verify_sha256,
            retries=retries,
        )

    return paths


def main(argv: Optional[List[str]] = None) -> int:
    p = argparse.ArgumentParser(
        description="Servicio de descarga Hugging Face para Qwen-Image-2.1-Turbo (Q8_0) y MiniMax-H3-Image (Q8_0).",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    p.add_argument(
        "--models",
        nargs="+",
        default=["qwen", "minimax"],
        choices=["qwen", "minimax"],
        help="modelos a gestionar, en orden",
    )
    p.add_argument(
        "--models-dir",
        default=str(DEFAULT_MODELS_DIR),
        help="carpeta base donde se guardan los pesos",
    )
    p.add_argument(
        "--qwen-quant",
        default=DEFAULT_QUANTS["qwen"],
        choices=list(QWEN_DIFFUSION_SPECS.keys()),
        help="cuantización del DiT Qwen-Image-2.1-Turbo",
    )
    p.add_argument(
        "--qwen-llm",
        default=DEFAULT_LLM_VARIANTS["qwen"],
        choices=list(QWEN_LLM_SPECS.keys()),
        help="variante del text encoder Qwen3-VL-8B",
    )
    p.add_argument(
        "--minimax-quant",
        default=DEFAULT_QUANTS["minimax"],
        choices=list(MINIMAX_DIFFUSION_SPECS.keys()),
        help="cuantización del DiT MiniMax-H3-Image",
    )
    p.add_argument(
        "--minimax-llm",
        default=DEFAULT_LLM_VARIANTS["minimax"],
        choices=list(MINIMAX_LLM_SPECS.keys()),
        help="variante del text encoder Qwen3-VL-32B de MiniMax-H3",
    )
    p.add_argument(
        "--minimax-vae",
        default=DEFAULT_VAE_VARIANTS["minimax"],
        choices=list(MINIMAX_VAE_SPECS.keys()),
        help="variante del VAE de MiniMax-H3-Image",
    )
    p.add_argument(
        "--check",
        action="store_true",
        help="muestra estado, URLs y espacio requerido sin descargar nada",
    )
    p.add_argument(
        "--dry-run",
        action="store_true",
        help="imprime qué se descargaría sin descargar nada",
    )
    p.add_argument(
        "--verify-sha256",
        action="store_true",
        help="verifica SHA-256 tras descargar (lento en archivos >20 GB)",
    )
    p.add_argument("--retries", type=int, default=5, help="reintentos por archivo")
    p.add_argument("--hf-token", default=None, help="token opcional de Hugging Face (o env HF_TOKEN)")
    p.add_argument("--log-level", default="DEBUG", choices=["DEBUG", "INFO", "WARNING", "ERROR"])
    args = p.parse_args(argv)

    logging.basicConfig(
        level=getattr(logging, args.log_level.upper(), logging.DEBUG),
        format="%(asctime)s [%(levelname)-5s] [%(name)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        stream=sys.stdout,
        force=True,
    )
    logging.getLogger("urllib3").setLevel(logging.WARNING)

    models_dir = Path(args.models_dir)
    quants = {"qwen": args.qwen_quant, "minimax": args.minimax_quant}
    llms = {"qwen": args.qwen_llm, "minimax": args.minimax_llm}
    vaes = {"qwen": DEFAULT_VAE_VARIANTS["qwen"], "minimax": args.minimax_vae}

    rows, total_bytes, missing_bytes = inspect_models_status(
        args.models,
        models_dir=models_dir,
        quants=quants,
        llm_variants=llms,
        vae_variants=vaes,
    )

    probe = models_dir if models_dir.exists() else models_dir.parent
    probe = probe if probe.exists() else Path(".")
    free_bytes = shutil.disk_usage(probe).free

    logger.info("Carpeta de modelos : %s", models_dir)
    logger.info("Tamaño total       : %s", human_bytes(total_bytes))
    logger.info("Pendiente descargar: %s", human_bytes(missing_bytes))
    logger.info("Espacio libre disco: %s", human_bytes(free_bytes))
    for row in rows:
        spec: ModelFileSpec = row["spec"]  # type: ignore[assignment]
        status = "OK" if row["complete"] else (
            f"PARCIAL ({human_bytes(int(row['partial_bytes']))})"
            if int(row["partial_bytes"]) > 0
            else "FALTA"
        )
        logger.info(
            "  [%-7s %-5s] %-18s %10s  %s",
            row["model_key"],
            row["role"],
            status,
            human_bytes(spec.size_bytes),
            row["path"],
        )
        if args.check or args.dry_run:
            logger.debug("      URL: %s", spec.url)

    if args.check or args.dry_run:
        return 0

    for mk in args.models:
        ensure_model_files(
            mk,
            models_dir=models_dir,
            quant=quants[mk],
            llm_variant=llms[mk],
            vae_variant=vaes[mk],
            download=True,
            verify_sha256=args.verify_sha256,
            dry_run=False,
            hf_token=args.hf_token,
            retries=args.retries,
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
