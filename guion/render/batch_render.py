#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
batch_render.py — Renderizado por lotes (CPU) de los prompts de "Ceniza y Corona".

Lee un JSON con los prompts de cada escena/subescena del guion y ejecuta `sd-cli`
una vez por imagen y variante, en paralelo, con reanudación, reintentos y registro.

Ejemplos
--------
# Lote completo con el preset por defecto (qwen-turbo), 2 workers
python batch_render.py --sd-cli ./build/bin/sd-cli --json prompts.json \
    --out-dir renders --workers 2

# Solo el arco 3, con el modelo MiniMax, sobrescribir lo ya renderizado
python batch_render.py --sd-cli sd-cli --json prompts.json --arco 3 \
    --preset minimax --overwrite

# Ver qué se ejecutaría, sin ejecutar nada
python batch_render.py --sd-cli sd-cli --json prompts.json --dry-run

# Cortar limpio a las 8 horas (se reanuda en la siguiente pasada)
python batch_render.py --sd-cli sd-cli --json prompts.json --max-runtime 8h

Notas
-----
* Solo CPU. Los presets ya llevan `--offload-to-cpu` / `--rng cpu`.
* Cada imagen se guarda en `--out-dir/<id>/<id>.png`, donde `id` codifica
  arco, escena, subescena y nombre (p. ej. `a3-e2.1-s1-puente-del-canal`).
* Junto al PNG se escribe `<id>.json` con el prompt, el comando y los tiempos.
* Si el PNG ya existe y no hay `--overwrite`, la imagen se salta (reanudable).
"""

from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import json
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
from typing import Any, Dict, List, Optional


# --------------------------------------------------------------------------- #
# Presets de modelo
# --------------------------------------------------------------------------- #

PRESETS: Dict[str, Dict[str, Any]] = {
    # Qwen-Image-2.1-Turbo cuantizado (https://huggingface.co/abenzerps/Qwen-Image-2.1-Turbo-Quantized)
    "qwen-turbo": {
        "model": "models/qwen-image-2.1-turbo-Q4_K_M.gguf",
        "llm": "models/qwen3vl_8b_int8_convrot.safetensors",
        "vae": "models/qwen_image_2.1_vae_bf16.safetensors",
        "sigmas": "qwen-image-2.1-turbo",
        "steps": 8,
        "cfg_scale": 1.0,
        "sampling_method": "euler",
        "size_flags": ["--width", "--height"],
        "seed_args": ["--seed", "{seed}"],
        "extra": ["--offload-to-cpu"],
        "negative_prompt_flag": "--negative-prompt",
        "width": 1024,
        "height": 1024,
    },
    # MiniMax-H3-Image cuantizado (https://huggingface.co/unsloth/MiniMax-H3-Image-GGUF)
    "minimax": {
        "model": "minimax_h3_image_pruned-UD-Q4_K_XL.gguf",
        "llm": "qwen3vl_32b_minimax_h3-Q4_K_M.gguf",
        "vae": "diffusion_pytorch_model.safetensors",
        "sigmas": "minimax-h3-image",
        "steps": 6,
        "cfg_scale": 1.0,
        "sampling_method": "euler",
        "size_flags": ["-W", "-H"],
        "seed_args": ["--rng", "cpu"],
        "extra": [],
        "negative_prompt_flag": "--negative-prompt",
        "width": 1024,
        "height": 1024,
    },
}


# --------------------------------------------------------------------------- #
# Utilidades
# --------------------------------------------------------------------------- #

_LOCK = threading.Lock()
_STOP = threading.Event()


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
    """Semilla reproducible derivada del id (para que cada imagen sea distinta)."""
    blob = "|".join(str(p) for p in parts).encode("utf-8")
    return int(hashlib.sha1(blob).hexdigest()[:8], 16) % (2**31 - 1)


def log(msg: str) -> None:
    with _LOCK:
        ts = time.strftime("%H:%M:%S")
        print(f"[{ts}] {msg}", flush=True)


# --------------------------------------------------------------------------- #
# Modelo de datos de una imagen
# --------------------------------------------------------------------------- #

@dataclass
class RenderJob:
    id: str
    prompt: str
    negative_prompt: str = ""
    preset: str = "qwen-turbo"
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
    # Metadatos del guion (solo para la carpeta y el registro)
    arco: Any = None
    capitulo: Any = None
    escena: Any = None
    subescena: Any = None
    nombre: str = ""
    titulo: str = ""
    archivo: str = ""
    notes: str = ""


def build_jobs(data: Dict[str, Any], cli: argparse.Namespace) -> List[RenderJob]:
    defaults = data.get("defaults", {})
    presets = dict(PRESETS)
    presets.update(data.get("presets", {}) or {})

    raw = data.get("images") or data.get("scenes") or data.get("prompts")
    if not raw:
        raise SystemExit("El JSON no contiene la lista 'images'.")

    jobs: List[RenderJob] = []
    seen: set = set()
    for item in raw:
        jid = item["id"]
        if jid in seen:
            raise SystemExit(f"ID duplicado en el JSON: {jid}")
        seen.add(jid)

        preset_name = item.get("preset", defaults.get("preset", "qwen-turbo"))
        if preset_name not in presets and preset_name not in PRESETS:
            raise SystemExit(f"{jid}: preset desconocido {preset_name!r}")

        params = item.get("params", {}) or {}
        jobs.append(
            RenderJob(
                id=jid,
                prompt=item["prompt"].strip(),
                negative_prompt=(
                    item.get("negative_prompt", "") or params.get("negative_prompt", "")
                ),
                preset=preset_name,
                seed=item.get("seed", params.get("seed", defaults.get("seed"))),
                variants=int(item.get("variants", params.get(
                    "variants", defaults.get("variants", 1)))),
                width=item.get("width", params.get("width")),
                height=item.get("height", params.get("height")),
                steps=item.get("steps", params.get("steps")),
                cfg_scale=item.get("cfg_scale", params.get("cfg_scale")),
                sampling_method=item.get("sampling_method", params.get("sampling_method")),
                sigmas=item.get("sigmas", params.get("sigmas")),
                model=item.get("model", params.get("model")),
                llm=item.get("llm", params.get("llm")),
                vae=item.get("vae", params.get("vae")),
                extra_args=list(item.get("extra_args", []) or params.get("extra_args", []) or []),
                arco=item.get("arco"),
                capitulo=item.get("capitulo"),
                escena=item.get("escena"),
                subescena=item.get("subescena"),
                nombre=item.get("nombre", ""),
                titulo=item.get("titulo", ""),
                archivo=item.get("archivo", ""),
                notes=item.get("notes", ""),
            )
        )
    return jobs


# --------------------------------------------------------------------------- #
# Construcción del comando
# --------------------------------------------------------------------------- #

def resolve(job: RenderJob, cli: argparse.Namespace, presets: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    cfg = dict(PRESETS.get(job.preset, {}))
    cfg.update(presets.get(job.preset, {}) or {})

    def pick(job_val, cli_val, key, default):
        if job_val is not None:
            return job_val
        if cli_val is not None:
            return cli_val
        return cfg.get(key, default)

    return {
        "model": pick(job.model, cli.model, "model", None),
        "llm": pick(job.llm, cli.llm, "llm", None),
        "vae": pick(job.vae, cli.vae, "vae", None),
        "sigmas": pick(job.sigmas, cli.sigmas, "sigmas", None),
        "steps": pick(job.steps, cli.steps, "steps", None),
        "cfg_scale": pick(job.cfg_scale, cli.cfg_scale, "cfg_scale", None),
        "sampling_method": pick(job.sampling_method, cli.sampling_method,
                                "sampling_method", "euler"),
        "width": pick(job.width, cli.width, "width", 1024),
        "height": pick(job.height, cli.height, "height", 1024),
        "size_flags": cfg.get("size_flags", ["--width", "--height"]),
        "seed_args": cfg.get("seed_args", ["--seed", "{seed}"]),
        "extra": list(cfg.get("extra", []) or []),
        "negative_prompt_flag": cfg.get("negative_prompt_flag", "--negative-prompt"),
    }


def build_command(job: RenderJob, cli: argparse.Namespace,
                  presets: Dict[str, Dict[str, Any]], out_png: Path) -> List[str]:
    r = resolve(job, cli, presets)
    if not r["model"]:
        raise SystemExit(f"{job.id}: falta el modelo de difusión (preset {job.preset!r}).")

    seed = (job.seed + job.variant - 1) if job.seed is not None \
        else stable_seed(job.id, job.variant)
    cmd: List[str] = [cli.sd_cli]
    cmd += ["--diffusion-model", str(r["model"])]
    if r["llm"]:
        cmd += ["--llm", str(r["llm"])]
    if r["vae"]:
        cmd += ["--vae", str(r["vae"])]
    if r["sigmas"]:
        cmd += ["--sigmas", str(r["sigmas"])]
    if r["steps"] is not None:
        cmd += ["--steps", str(r["steps"])]
    if r["cfg_scale"] is not None:
        cmd += ["--cfg-scale", str(r["cfg_scale"])]
    if r["sampling_method"]:
        cmd += ["--sampling-method", str(r["sampling_method"])]
    sf = r["size_flags"]
    cmd += [sf[0], str(r["width"]), sf[1], str(r["height"])]
    cmd += [a.replace("{seed}", str(seed)) for a in r["seed_args"]]
    cmd += r["extra"]
    if job.negative_prompt and r["negative_prompt_flag"]:
        cmd += [r["negative_prompt_flag"], job.negative_prompt]
    if cli.extra_args:
        cmd += shlex.split(cli.extra_args)
    cmd += job.extra_args
    cmd += ["-p", job.prompt, "-o", str(out_png)]
    return cmd


# --------------------------------------------------------------------------- #
# Ejecución
# --------------------------------------------------------------------------- #

def run_job(job: RenderJob, cli: argparse.Namespace,
            presets: Dict[str, Dict[str, Any]], out_dir: Path) -> Dict[str, Any]:
    folder = out_dir / job.id
    folder.mkdir(parents=True, exist_ok=True)
    # Con una sola variante se conserva el nombre simple <id>.png;
    # con varias, cada variante es <id>-vNN.png dentro de la misma carpeta <id>/.
    stem = f"{job.id}-v{job.variant:02d}" if job.variants > 1 else job.id
    out_png = folder / f"{stem}.png"
    out_meta = folder / f"{stem}.json"
    tmp_png = folder / f"{stem}.tmp.png"

    if out_png.exists() and out_png.stat().st_size > 0 and not cli.overwrite:
        return {"id": job.id, "status": "skipped", "path": str(out_png)}

    cmd = build_command(job, cli, presets, tmp_png)
    started = time.time()
    result: Dict[str, Any] = {
        "id": job.id,
        "variant": job.variant,
        "variants": job.variants,
        "arco": job.arco,
        "capitulo": job.capitulo,
        "escena": job.escena,
        "subescena": job.subescena,
        "nombre": job.nombre,
        "titulo": job.titulo,
        "archivo": job.archivo,
        "preset": job.preset,
        "prompt": job.prompt,
        "negative_prompt": job.negative_prompt,
        "command": " ".join(shlex.quote(c) for c in cmd),
        "output": str(out_png),
    }

    if cli.dry_run:
        result["status"] = "dry-run"
        return result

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
            log(f"TIMEOUT {stem} (intento {attempt})")
            continue
        except OSError as exc:
            result["last_error"] = f"{exc} (intento {attempt}/{attempts})"
            log(f"ERROR   {stem}: {exc}")
            continue

        result["returncode"] = proc.returncode
        if cli.verbose:
            result["stdout_tail"] = proc.stdout[-2000:]
            result["stderr_tail"] = proc.stderr[-2000:]

        if proc.returncode == 0 and tmp_png.exists() and tmp_png.stat().st_size > 0:
            tmp_png.replace(out_png)
            result["status"] = "ok"
            result["seconds"] = round(time.time() - started, 2)
            result["bytes"] = out_png.stat().st_size
            out_meta.write_text(json.dumps(result, indent=2, ensure_ascii=False), "utf-8")
            log(f"OK      {stem}  ({human_secs(result['seconds'])})")
            return result

        tail = (proc.stderr or proc.stdout or "").strip().splitlines()
        result["last_error"] = (tail[-1] if tail else f"código {proc.returncode}") + \
            f" (intento {attempt}/{attempts})"
        log(f"FALLA   {stem}: {result['last_error']}")

    if tmp_png.exists():
        tmp_png.unlink()
    result["status"] = "failed"
    result["seconds"] = round(time.time() - started, 2)
    out_meta.write_text(json.dumps(result, indent=2, ensure_ascii=False), "utf-8")
    return result


# --------------------------------------------------------------------------- #
# Principal
# --------------------------------------------------------------------------- #

def duration_type(text: str) -> float:
    return parse_duration(text)


def main(argv: Optional[List[str]] = None) -> int:
    p = argparse.ArgumentParser(
        description="Renderiza por lotes los prompts de Ceniza y Corona con sd-cli (solo CPU).",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    p.add_argument("--sd-cli", required=True, help="ruta al binario sd-cli")
    p.add_argument("--json", required=True, dest="json_path", help="ruta al JSON de prompts")
    p.add_argument("--out-dir", default="renders", help="carpeta base de salida")
    p.add_argument("--workers", type=int, default=2,
                   help="procesos sd-cli en paralelo (CPU: 1-2 recomendado)")

    # Preset y selección
    p.add_argument("--preset", default=None, choices=sorted(set(PRESETS)),
                   help="preset de modelo (por defecto, el del JSON)")
    p.add_argument("--ids", nargs="*", default=None, help="solo estos ids")
    p.add_argument("--arco", nargs="*", default=None,
                   help="solo estos arcos (0..5, 6, 6b, 6c, 7)")
    p.add_argument("--limit", type=int, default=None, help="máximo de imágenes")

    # Variantes (varias semillas por prompt, para escanear antes de un lote largo)
    p.add_argument("--variants", type=int, default=None,
                   help="semillas por prompt (sobrescribe el JSON; 1 = sin variantes)")
    p.add_argument("--variant-index", type=int, default=None,
                   help="renderizar solo esta variante (1..N), para repartir el trabajo")

    # Parámetros opcionales (sobrescriben preset y JSON)
    p.add_argument("--model", default=None, help="GGUF de difusión")
    p.add_argument("--llm", default=None, help="modelo de lenguaje (rewriter); vacío para omitir")
    p.add_argument("--vae", default=None, help="VAE")
    p.add_argument("--sigmas", default=None, help="tabla de sigmas")
    p.add_argument("--steps", type=int, default=None)
    p.add_argument("--cfg-scale", type=float, default=None)
    p.add_argument("--sampling-method", default=None)
    p.add_argument("--width", type=int, default=None)
    p.add_argument("--height", type=int, default=None)
    p.add_argument("--seed", type=int, default=None, help="semilla fija para todas las imágenes")
    p.add_argument("--extra-args", default="", help="argumentos extra para sd-cli")

    # Comportamiento del lote
    p.add_argument("--timeout", type=int, default=1800, help="timeout por imagen (s)")
    p.add_argument("--retry", type=int, default=1, help="reintentos por imagen")
    p.add_argument("--overwrite", action="store_true", help="volver a renderizar lo existente")
    p.add_argument("--dry-run", action="store_true", help="imprimir comandos sin ejecutar")
    p.add_argument("--verbose", action="store_true", help="guardar stdout/stderr de sd-cli")
    p.add_argument("--shuffle", action="store_true", help="orden aleatorio del lote")
    p.add_argument("--max-runtime", type=duration_type, default=None,
                   help="detenerse limpiamente tras este tiempo (ej.: 8h, 2d)")
    p.add_argument("--log-file", default="batch_render.log.jsonl", help="registro JSONL")

    cli = p.parse_args(argv)

    if cli.llm == "":
        cli.llm = ""  # se omite el flag --llm

    data = json.loads(Path(cli.json_path).read_text("utf-8"))
    presets = dict(PRESETS)
    presets.update(data.get("presets", {}) or {})
    if cli.preset:
        data.setdefault("defaults", {})["preset"] = cli.preset

    jobs = build_jobs(data, cli)
    if cli.preset:
        for j in jobs:
            j.preset = cli.preset
    if cli.seed is not None:
        for j in jobs:
            j.seed = cli.seed
    if cli.ids:
        wanted = set(cli.ids)
        jobs = [j for j in jobs if j.id in wanted]
    if cli.arco:
        wanted_arcos = {str(a) for a in cli.arco}
        jobs = [j for j in jobs if str(j.arco) in wanted_arcos]

    # Expandir variantes: un trabajo por (prompt x variante)
    if cli.variants is not None:
        for j in jobs:
            j.variants = max(1, cli.variants)
    expanded: List[RenderJob] = []
    for j in jobs:
        if j.variants <= 1:
            expanded.append(j)
        else:
            expanded.extend(replace(j, variant=k) for k in range(1, j.variants + 1))
    jobs = expanded
    if cli.variant_index is not None:
        jobs = [j for j in jobs if j.variant == cli.variant_index]

    if cli.shuffle:
        import random
        random.Random(42).shuffle(jobs)
    if cli.limit:
        jobs = jobs[: cli.limit]

    out_dir = Path(cli.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    n_prompts = len({j.id for j in jobs})
    log(f"{len(jobs)} imágenes ({n_prompts} prompts) · preset {data.get('defaults', {}).get('preset')} · "
        f"{cli.workers} workers · salida en {out_dir}/")
    if not jobs:
        log("Nada que hacer.")
        return 0

    started = time.time()
    deadline = started + cli.max_runtime if cli.max_runtime else None
    results: List[Dict[str, Any]] = []
    counts = {"ok": 0, "skipped": 0, "failed": 0, "cancelled": 0, "dry-run": 0}

    def _sig_handler(signum, frame):  # noqa: ARG001
        log("Señal recibida: cancelando lo pendiente (lo ya renderizado se conserva).")
        _STOP.set()

    signal.signal(signal.SIGINT, _sig_handler)
    signal.signal(signal.SIGTERM, _sig_handler)

    log_path = Path(cli.log_file)
    with log_path.open("a", encoding="utf-8") as logf:
        with concurrent.futures.ThreadPoolExecutor(max_workers=cli.workers) as pool:
            futures = {pool.submit(run_job, j, cli, presets, out_dir): j for j in jobs}
            for fut in concurrent.futures.as_completed(futures):
                if deadline and time.time() > deadline:
                    _STOP.set()
                try:
                    res = fut.result()
                except Exception as exc:  # pragma: no cover
                    j = futures[fut]
                    res = {"id": j.id, "status": "failed", "last_error": repr(exc)}
                results.append(res)
                counts[res["status"]] = counts.get(res["status"], 0) + 1
                logf.write(json.dumps(res, ensure_ascii=False) + "\n")
                logf.flush()
                done = sum(counts.values())
                log(f"[{done}/{len(jobs)}] {res['status']:<8} {res['id']}"
                    + (f" v{res['variant']:02d}" if res.get("variants", 1) > 1 else ""))

    elapsed = time.time() - started
    summary = {
        "total": len(jobs),
        "counts": counts,
        "elapsed": human_secs(elapsed),
        "out_dir": str(out_dir),
        "log_file": str(log_path),
        "finished_at": time.strftime("%Y-%m-%d %H:%M:%S"),
    }
    (out_dir / "_summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False), "utf-8"
    )
    log(f"Terminado en {human_secs(elapsed)} · {counts}")
    failed = [r for r in results if r["status"] == "failed"]
    if failed:
        log(f"{len(failed)} fallidas (ver {log_path}). Relanza el mismo comando para reintentar.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
