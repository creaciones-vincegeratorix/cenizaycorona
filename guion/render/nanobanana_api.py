#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
nanobanana_api.py — Cliente de Google AI Studio (Gemini API) para la familia
Nano Banana con verificación previa de límites, logging estándar (DEBUG) y
rate-limiting adaptativo capaz de esperar hasta terminar todo el lote.

Características:
  * Carga `AISTUDIO_API_KEY` desde `.env` (raíz del repo, `guion/render/.env` o CWD)
    o desde variables de entorno, sin exponer jamás la clave en logs ni JSON.
  * Selección flexible del modelo interno (`2.1`, `flash`, `flash-lite`, `lite`,
    `pro`, `2.5`, o cualquier ID `gemini-...` de AI Studio).
  * Verifica límites y acceso ANTES de crear imágenes (`check_limits`):
      - Valida la API key y disponibilidad del modelo Nano Banana elegido
      - Lee `inputTokenLimit` y `outputTokenLimit` reales de `/v1beta/models`
      - Ejecuta `:countTokens` (gratuito) sobre el prompt más largo del lote
      - Revisa el contador diario persistente (RPD, reiniciado a medianoche PT)
  * Respeta límites activamente y permanece ejecutándose hasta terminar (`stay_until_finish`):
      - Ventana deslizante RPM/IPM + espaciado mínimo entre peticiones
      - Tope diario RPD persistente (`_rate_state.json`, fecha Pacific Time)
      - Si se alcanza RPD diario (local o HTTP 429 `PerDay`), espera limpiamente
        hasta el próximo reinicio de medianoche Pacific Time (+ margen) y reanuda
      - Si ocurre un 429 transitorio (RPM/IPM) o 5xx/red, aplica enfriamiento
        adaptativo (`RetryInfo`/`Retry-After` + backoff con tope) y reintenta
      - Si la cuota es `0` (Free Tier sin facturación) o la clave/modelo es inválida,
        detiene de inmediato con mensaje claro.

Uso directo
-----------
python3 guion/render/nanobanana_api.py --check-limits
python3 guion/render/nanobanana_api.py --check-limits --api-model pro
"""

from __future__ import annotations

import argparse
import base64
import collections
import datetime
import io
import json
import logging
import os
import random
import re
import sys
import threading
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Deque, Dict, List, Optional, Tuple

try:
    import requests
except ImportError:  # pragma: no cover
    sys.exit("Se necesita requests: pip install requests")

try:
    from PIL import Image
except ImportError:  # pragma: no cover
    sys.exit("Se necesita Pillow: pip install pillow")

try:
    from zoneinfo import ZoneInfo
except ImportError:  # pragma: no cover
    ZoneInfo = None  # type: ignore


logger = logging.getLogger("nanobanana_api")

API_BASE = "https://generativelanguage.googleapis.com/v1beta"
ENV_VAR_NAME = "AISTUDIO_API_KEY"
DEFAULT_API_MODEL = "gemini-nano-banana-2.1"

# Alias cortos -> ID oficial verificado en Google AI Studio (/v1beta/models)
MODEL_ALIASES: Dict[str, str] = {
    # Nano Banana 2.1 (default más reciente)
    "nanobanana": "gemini-nano-banana-2.1",
    "nano-banana": "gemini-nano-banana-2.1",
    "nanobanana-2.1": "gemini-nano-banana-2.1",
    "nano-banana-2.1": "gemini-nano-banana-2.1",
    "2.1": "gemini-nano-banana-2.1",
    "default": "gemini-nano-banana-2.1",
    # Nano Banana 2 (Flash 3.1)
    "flash": "gemini-3.1-flash-image",
    "3.1-flash": "gemini-3.1-flash-image",
    "flash-3.1": "gemini-3.1-flash-image",
    "nanobanana-flash": "gemini-3.1-flash-image",
    "nanobanana2": "gemini-3.1-flash-image",
    "nano-banana-2": "gemini-3.1-flash-image",
    "2": "gemini-3.1-flash-image",
    "flash-preview": "gemini-3.1-flash-image-preview",
    # Nano Banana 2 Lite (Flash-Lite 3.1)
    "lite": "gemini-3.1-flash-lite-image",
    "flash-lite": "gemini-3.1-flash-lite-image",
    "2-lite": "gemini-3.1-flash-lite-image",
    "nanobanana-lite": "gemini-3.1-flash-lite-image",
    "nano-banana-lite": "gemini-3.1-flash-lite-image",
    "nano-banana-2-lite": "gemini-3.1-flash-lite-image",
    # Nano Banana Pro (Gemini 3 Pro Image)
    "pro": "gemini-3-pro-image",
    "3-pro": "gemini-3-pro-image",
    "nanobanana-pro": "gemini-3-pro-image",
    "nano-banana-pro": "gemini-3-pro-image",
    "pro-preview": "gemini-3-pro-image-preview",
    "nano-banana-pro-preview": "nano-banana-pro-preview",
    # Nano Banana original (Gemini 2.5 Flash Image)
    "flash-2.5": "gemini-2.5-flash-image",
    "2.5": "gemini-2.5-flash-image",
    "2.5-flash": "gemini-2.5-flash-image",
    "nanobanana-1": "gemini-2.5-flash-image",
    "1": "gemini-2.5-flash-image",
    "legacy": "gemini-2.5-flash-image",
}

SUPPORTED_ASPECT_RATIOS: List[Tuple[str, float]] = [
    ("1:1", 1.0),
    ("4:3", 4.0 / 3.0),
    ("3:4", 3.0 / 4.0),
    ("3:2", 3.0 / 2.0),
    ("2:3", 2.0 / 3.0),
    ("16:9", 16.0 / 9.0),
    ("9:16", 9.0 / 16.0),
    ("5:4", 5.0 / 4.0),
    ("4:5", 4.0 / 5.0),
    ("21:9", 21.0 / 9.0),
]

# Modelos que soportan imageConfig.imageSize ("1K" | "2K" | "4K")
MODELS_WITH_IMAGE_SIZE = (
    "gemini-nano-banana-2.1",
    "gemini-3.1-flash-image",
    "gemini-3.1-flash-image-preview",
    "gemini-3.1-flash-lite-image",
    "gemini-3-pro-image",
    "gemini-3-pro-image-preview",
    "nano-banana-pro-preview",
)


# --------------------------------------------------------------------------- #
# Excepciones tipadas de cuota / rate-limit
# --------------------------------------------------------------------------- #

class NanoBananaError(RuntimeError):
    """Error base del cliente Nano Banana."""


class QuotaZeroError(NanoBananaError):
    """Cuota = 0 (p. ej. Free Tier sin facturación para generación de imágenes)."""


class DailyQuotaExhaustedError(NanoBananaError):
    """Límite diario (RPD) alcanzado; se reinicia a medianoche Pacific Time."""


class RateLimitError(NanoBananaError):
    """Límite transitorio por minuto (RPM/IPM/TPM) o sobrecarga 429/503."""

    def __init__(self, message: str, retry_after: float = 15.0) -> None:
        super().__init__(message)
        self.retry_after = max(1.0, float(retry_after))


class ContentBlockedError(NanoBananaError):
    """La API devolvió una respuesta sin imagen (p. ej. IMAGE_SAFETY / NO_IMAGE)."""


# --------------------------------------------------------------------------- #
# Utilidades de .env, nombres de modelo, tiempo PT y aspect ratio
# --------------------------------------------------------------------------- #

def is_nanobanana_selector(value: Optional[str]) -> bool:
    """Devuelve True si `--model` apunta a Nano Banana (incluye `nanobanana:pro`, `nanobanana:flash`, etc.)."""
    if not value:
        return False
    s = value.strip()
    if Path(s).suffix.lower() in (".gguf", ".safetensors", ".ckpt", ".pt", ".bin"):
        return False
    if "/" in s or "\\" in s:
        return False
    low = s.lower()
    if low.startswith(("nanobanana:", "nano-banana:")):
        return True
    if low in MODEL_ALIASES:
        return True
    if low.startswith(("gemini-", "nano-banana", "nanobanana")):
        return True
    return False


def resolve_api_model(name: Optional[str]) -> str:
    """
    Resuelve alias amigables ('nanobanana', 'flash', 'pro', 'lite', '2.1',
    'nanobanana:pro', 'nanobanana:flash', ...) al ID oficial de AI Studio.
    """
    if not name:
        return DEFAULT_API_MODEL
    cleaned = name.strip()
    if cleaned.startswith("models/"):
        cleaned = cleaned[len("models/"):]
    low = cleaned.lower()
    if ":" in low and low.split(":", 1)[0] in ("nanobanana", "nano-banana"):
        inner = cleaned.split(":", 1)[1].strip()
        return resolve_api_model(inner)
    return MODEL_ALIASES.get(low, cleaned)


def _parse_env_file(path: Path) -> Dict[str, str]:
    values: Dict[str, str] = {}
    if not path.exists() or not path.is_file():
        return values
    for raw_line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[len("export "):].strip()
        if "=" not in line:
            continue
        key, val = line.split("=", 1)
        key = key.strip()
        val = val.strip()
        if not key:
            continue
        if len(val) >= 2 and val[0] == val[-1] and val[0] in ("'", '"'):
            val = val[1:-1]
        else:
            val = re.split(r"\s+#", val, maxsplit=1)[0].strip()
        values[key] = val
    return values


def load_aistudio_api_key(
    env_file: Optional[Path] = None,
    var_name: str = ENV_VAR_NAME,
) -> Tuple[str, str]:
    """
    Carga `AISTUDIO_API_KEY` desde `.env` o entorno.
    Devuelve `(api_key, origen_legible)` sin exponer nunca el secreto.
    """
    candidates: List[Path] = []
    if env_file is not None:
        candidates.append(Path(env_file))
    else:
        script_dir = Path(__file__).resolve().parent
        repo_root = script_dir.parents[1] if len(script_dir.parents) >= 2 else script_dir
        for p in (Path.cwd() / ".env", script_dir / ".env", repo_root / ".env"):
            if p not in candidates:
                candidates.append(p)

    if env_file is not None:
        parsed = _parse_env_file(Path(env_file))
        if parsed.get(var_name):
            logger.debug("Cargada %s desde --env-file=%s", var_name, env_file)
            return parsed[var_name], str(Path(env_file))

    env_val = os.environ.get(var_name, "").strip()
    if env_val:
        logger.debug("Cargada %s desde variable de entorno", var_name)
        return env_val, f"env:{var_name}"

    for cand in candidates:
        parsed = _parse_env_file(cand)
        if parsed.get(var_name):
            logger.debug("Cargada %s desde %s", var_name, cand)
            return parsed[var_name], str(cand)

    searched = ", ".join(str(c) for c in candidates)
    raise NanoBananaError(
        f"No se encontró {var_name} en el entorno ni en ({searched}). "
        f"Añade `{var_name}=tu_clave` a `.env`."
    )


def mask_key(api_key: str) -> str:
    if len(api_key) <= 8:
        return "***"
    return f"{api_key[:4]}...{api_key[-4:]}"


def _pacific_now() -> datetime.datetime:
    if ZoneInfo is not None:
        try:
            return datetime.datetime.now(ZoneInfo("America/Los_Angeles"))
        except Exception:
            pass
    tz = datetime.timezone(datetime.timedelta(hours=-8))
    return datetime.datetime.now(tz)


def pacific_date_str() -> str:
    """Fecha actual en Pacific Time (cuando se reinician las cuotas RPD de Gemini API)."""
    return _pacific_now().strftime("%Y-%m-%d")


def seconds_until_next_pacific_midnight(buffer_seconds: float = 90.0) -> Tuple[float, str]:
    """Segundos hasta la próxima medianoche Pacific Time (+ margen) y timestamp legible."""
    now_pt = _pacific_now()
    next_day = (now_pt + datetime.timedelta(days=1)).replace(
        hour=0, minute=0, second=0, microsecond=0
    )
    wake_pt = next_day + datetime.timedelta(seconds=max(0.0, buffer_seconds))
    wait_s = max(60.0, (wake_pt - now_pt).total_seconds())
    return wait_s, wake_pt.strftime("%Y-%m-%d %H:%M:%S %Z")


def map_aspect_ratio(width: int, height: int, override: Optional[str] = None) -> str:
    if override and override.lower() != "auto":
        return override
    if width <= 0 or height <= 0:
        return "1:1"
    target = float(width) / float(height)
    best_name = "1:1"
    best_err = float("inf")
    for name, ratio in SUPPORTED_ASPECT_RATIOS:
        err = abs(ratio - target)
        if err < best_err:
            best_err = err
            best_name = name
    return best_name


def map_image_size(width: int, height: int, override: Optional[str] = None) -> str:
    if override and override.lower() != "auto":
        return override.upper()
    longest = max(int(width), int(height))
    if longest <= 1280:
        return "1K"
    if longest <= 2560:
        return "2K"
    return "4K"


# --------------------------------------------------------------------------- #
# Parseo estructurado de errores y delays de Gemini API
# --------------------------------------------------------------------------- #

def _parse_retry_delay_seconds(raw: Any) -> Optional[float]:
    if raw is None:
        return None
    if isinstance(raw, (int, float)):
        return float(raw)
    s = str(raw).strip()
    m = re.match(r"^(\d+(?:\.\d+)?)\s*s?$", s, re.IGNORECASE)
    if m:
        return float(m.group(1))
    return None


def classify_api_error(resp: requests.Response) -> NanoBananaError:
    """
    Inspecciona un error HTTP de Gemini API y distingue:
      - QuotaZeroError (limit: 0 / free tier sin acceso a imagen)
      - DailyQuotaExhaustedError (cuota RPD diaria agotada)
      - RateLimitError (RPM/IPM/TPM transitorio o 5xx con retryDelay exacto)
      - NanoBananaError (otros errores permanentes 4xx)
    """
    status = resp.status_code
    retry_after = _parse_retry_delay_seconds(resp.headers.get("Retry-After"))
    body_text = ""
    err_obj: Dict[str, Any] = {}
    try:
        payload = resp.json()
        err_obj = payload.get("error", {}) if isinstance(payload, dict) else {}
        body_text = json.dumps(payload, ensure_ascii=False)
    except Exception:
        body_text = (resp.text or "")[:800]

    msg = str(err_obj.get("message") or body_text or f"HTTP {status}").strip()
    details = err_obj.get("details") or []

    quota_violations: List[Dict[str, Any]] = []
    for d in details:
        if not isinstance(d, dict):
            continue
        dtype = str(d.get("@type", ""))
        if "RetryInfo" in dtype and d.get("retryDelay"):
            parsed = _parse_retry_delay_seconds(d.get("retryDelay"))
            if parsed is not None:
                retry_after = max(retry_after or 0.0, parsed)
        if "QuotaFailure" in dtype and isinstance(d.get("violations"), list):
            for v in d["violations"]:
                if isinstance(v, dict):
                    quota_violations.append(v)

    lower_blob = (msg + " " + json.dumps(quota_violations, ensure_ascii=False)).lower()
    logger.debug(
        "Clasificando error API HTTP %s (retry_after=%s, violations=%d): %s",
        status,
        retry_after,
        len(quota_violations),
        msg[:300],
    )

    if status == 429:
        has_zero_limit = (
            "limit: 0" in lower_blob
            or any(str(v.get("quotaValue", "")).strip() == "0" for v in quota_violations)
        )
        if has_zero_limit:
            return QuotaZeroError(
                f"HTTP 429 — Cuota 0 para este modelo Nano Banana (probable Free Tier sin facturación "
                f"habilitada en Google AI Studio): {msg}"
            )

        is_daily = any(
            tok in lower_blob
            for tok in ("perday", "per_day", "requestsperday", "daily", "generaterequestsperday")
        )
        if is_daily:
            return DailyQuotaExhaustedError(
                f"HTTP 429 — Cuota diaria (RPD) agotada en AI Studio (se reinicia a medianoche PT): {msg}"
            )

        wait_s = retry_after if retry_after is not None else 20.0
        return RateLimitError(
            f"HTTP 429 — Rate limit temporal ({wait_s:.1f}s): {msg}",
            retry_after=wait_s,
        )

    if status in (408, 500, 502, 503, 504):
        wait_s = retry_after if retry_after is not None else 10.0
        return RateLimitError(
            f"HTTP {status} — Error temporal del servidor ({wait_s:.1f}s): {msg}",
            retry_after=wait_s,
        )

    return NanoBananaError(f"HTTP {status}: {msg}")


# --------------------------------------------------------------------------- #
# Rate Limiter persistente (RPM/IPM ventana móvil + RPD diario PT + espera)
# --------------------------------------------------------------------------- #

class ApiRateLimiter:
    """
    Controlador de cuota thread-safe para respetar límites de AI Studio:
      * Ventana móvil de 60s + espaciado suave (`60 / effective_rpm`)
      * Tope diario RPD persistido en `_rate_state.json` (fecha Pacific Time)
      * Barrera global de enfriamiento + reducción adaptativa de RPM tras un 429
      * Espera automática hasta reinicio diario PT cuando `wait_on_daily_limit=True`
    """

    def __init__(
        self,
        *,
        rpm: float = 10.0,
        rpd: int = 1000,
        min_delay: float = 0.0,
        state_path: Optional[Path] = None,
        model_id: str = DEFAULT_API_MODEL,
        stop_event: Optional[threading.Event] = None,
        deadline: Optional[float] = None,
    ) -> None:
        self._lock = threading.Lock()
        self.configured_rpm = max(0.5, float(rpm))
        self.effective_rpm = self.configured_rpm
        self.rpd = max(0, int(rpd))  # 0 = sin límite local
        self.min_delay = max(0.0, float(min_delay))
        self.state_path = state_path
        self.model_id = model_id
        self.stop_event = stop_event
        self.deadline = deadline

        self._timestamps: Deque[float] = collections.deque()
        self._last_request_at: float = 0.0
        self._backoff_until: float = 0.0
        self._daily_date: str = pacific_date_str()
        self._daily_count: int = 0
        self._load_state()

    def _load_state(self) -> None:
        if not self.state_path or not self.state_path.exists():
            return
        try:
            data = json.loads(self.state_path.read_text(encoding="utf-8"))
            today = pacific_date_str()
            if data.get("pacific_date") == today and data.get("model_id") == self.model_id:
                self._daily_date = today
                self._daily_count = int(data.get("requests_today", 0))
                logger.debug(
                    "Estado RPD cargado desde %s: %d/%s hoy (%s PT)",
                    self.state_path,
                    self._daily_count,
                    self.rpd or "ilimitado",
                    today,
                )
        except Exception as exc:
            logger.debug("No se pudo leer estado RPD %s: %s", self.state_path, exc)

    def _save_state_locked(self) -> None:
        if not self.state_path:
            return
        try:
            self.state_path.parent.mkdir(parents=True, exist_ok=True)
            payload = {
                "model_id": self.model_id,
                "pacific_date": self._daily_date,
                "requests_today": self._daily_count,
                "configured_rpm": self.configured_rpm,
                "effective_rpm": round(self.effective_rpm, 2),
                "rpd_limit": self.rpd,
                "updated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
            }
            tmp = self.state_path.with_suffix(".tmp")
            tmp.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
            tmp.replace(self.state_path)
        except Exception as exc:
            logger.debug("No se pudo guardar estado RPD %s: %s", self.state_path, exc)

    def _rollover_if_new_day_locked(self) -> bool:
        today = pacific_date_str()
        if today != self._daily_date:
            logger.info(
                "Reinicio de día Pacific Time detectado (%s -> %s): contador RPD reiniciado a 0.",
                self._daily_date,
                today,
            )
            self._daily_date = today
            self._daily_count = 0
            self.effective_rpm = self.configured_rpm
            self._save_state_locked()
            return True
        return False

    def snapshot(self) -> Dict[str, Any]:
        with self._lock:
            self._rollover_if_new_day_locked()
            rem = (max(0, self.rpd - self._daily_count) if self.rpd > 0 else None)
            return {
                "pacific_date": self._daily_date,
                "requests_today": self._daily_count,
                "rpd_limit": self.rpd,
                "rpd_remaining": rem,
                "configured_rpm": self.configured_rpm,
                "effective_rpm": round(self.effective_rpm, 2),
                "min_delay": self.min_delay,
            }

    def _check_cancelled(self) -> None:
        if self.stop_event is not None and self.stop_event.is_set():
            raise InterruptedError("Ejecución cancelada por señal.")
        if self.deadline is not None and time.time() > self.deadline:
            if self.stop_event is not None:
                self.stop_event.set()
            raise InterruptedError("Tiempo máximo (--max-runtime) alcanzado.")

    def _interruptible_sleep(self, seconds: float) -> None:
        if seconds <= 0:
            return
        end = time.monotonic() + seconds
        while True:
            self._check_cancelled()
            rem = end - time.monotonic()
            if rem <= 0:
                return
            step = min(rem, 2.0)
            if self.stop_event is not None:
                self.stop_event.wait(timeout=step)
            else:
                time.sleep(step)

    def wait_for_daily_reset(
        self,
        reason: str,
        *,
        on_before_sleep: Optional[Callable[[], None]] = None,
    ) -> None:
        """
        Espera de forma interrumpible hasta el reinicio diario (medianoche Pacific Time + 90s)
        emitiendo heartbeats periódicos en DEBUG/INFO.
        """
        wait_s, wake_str = seconds_until_next_pacific_midnight(buffer_seconds=90.0)
        logger.warning(
            "Límite diario RPD alcanzado (%s). Permaneciendo en espera %.1f min hasta reinicio PT (%s)...",
            reason,
            wait_s / 60.0,
            wake_str,
        )
        if on_before_sleep is not None:
            try:
                on_before_sleep()
            except Exception as exc:
                logger.debug("Callback previo a espera diaria falló (ignorado): %s", exc)

        target_mono = time.monotonic() + wait_s
        last_heartbeat = time.monotonic()
        while True:
            self._check_cancelled()
            rem = target_mono - time.monotonic()
            if rem <= 0:
                break
            now = time.monotonic()
            if now - last_heartbeat >= 300.0:
                logger.debug(
                    "Esperando reinicio diario PT (%s): faltan %.1f min...",
                    wake_str,
                    rem / 60.0,
                )
                last_heartbeat = now
            self._interruptible_sleep(min(rem, 15.0))

        with self._lock:
            self._daily_date = pacific_date_str()
            self._daily_count = 0
            self.effective_rpm = self.configured_rpm
            self._backoff_until = 0.0
            self._timestamps.clear()
            self._save_state_locked()
        logger.info("Reinicio diario PT completado (%s). Reanudando generación...", self._daily_date)

    def acquire(
        self,
        *,
        wait_on_daily_limit: bool = False,
        on_before_daily_sleep: Optional[Callable[[], None]] = None,
    ) -> None:
        """Espera hasta respetar RPM/min_delay/backoff y reserva 1 petición del RPD diario."""
        while True:
            self._check_cancelled()

            wait_s = 0.0
            daily_hit_reason: Optional[str] = None
            with self._lock:
                self._rollover_if_new_day_locked()
                if self.rpd > 0 and self._daily_count >= self.rpd:
                    daily_hit_reason = (
                        f"RPD local {self._daily_count}/{self.rpd} hoy {self._daily_date} PT"
                    )
                    if not wait_on_daily_limit:
                        raise DailyQuotaExhaustedError(
                            f"Límite diario local RPD alcanzado ({daily_hit_reason}). "
                            "Reanuda tras medianoche Pacific Time o usa --stay-until-finish."
                        )

                if daily_hit_reason is None:
                    now = time.monotonic()

                    if now < self._backoff_until:
                        wait_s = max(wait_s, self._backoff_until - now)

                    cutoff = now - 60.0
                    while self._timestamps and self._timestamps[0] <= cutoff:
                        self._timestamps.popleft()

                    max_in_window = max(1, int(self.effective_rpm))
                    if len(self._timestamps) >= max_in_window:
                        wait_s = max(wait_s, (self._timestamps[0] + 60.05) - now)

                    pacing = max(self.min_delay, 60.0 / self.effective_rpm)
                    if self._last_request_at > 0:
                        elapsed = now - self._last_request_at
                        if elapsed < pacing:
                            wait_s = max(wait_s, pacing - elapsed)

                    if wait_s <= 0.0:
                        self._timestamps.append(now)
                        self._last_request_at = now
                        self._daily_count += 1
                        self._save_state_locked()
                        logger.debug(
                            "Slot API adquirido: req_hoy=%d/%s · ventana_60s=%d/%d · eff_rpm=%.2f",
                            self._daily_count,
                            self.rpd or "∞",
                            len(self._timestamps),
                            max_in_window,
                            self.effective_rpm,
                        )
                        return

            if daily_hit_reason is not None:
                self.wait_for_daily_reset(daily_hit_reason, on_before_sleep=on_before_daily_sleep)
                continue

            logger.debug("Rate limiter: esperando %.2fs para respetar RPM=%.2f", wait_s, self.effective_rpm)
            self._interruptible_sleep(min(wait_s, 5.0))

    def refund_request(self) -> None:
        """Devuelve 1 slot del contador diario local si la petición fue rechazada sin consumirse."""
        with self._lock:
            if self._daily_count > 0:
                self._daily_count -= 1
                self._save_state_locked()

    def record_rate_limit(self, retry_after: float, *, max_backoff: float = 300.0) -> Tuple[float, float]:
        """Aplica enfriamiento global + jitter y reduce suavemente `effective_rpm`."""
        jitter = random.uniform(0.5, 2.5)
        wait_s = min(max_backoff, max(2.0, float(retry_after)) + jitter)
        with self._lock:
            now = time.monotonic()
            self._backoff_until = max(self._backoff_until, now + wait_s)
            self.effective_rpm = max(1.0, round(self.effective_rpm * 0.75, 2))
            self._save_state_locked()
            logger.debug(
                "Backoff global registrado: %.2fs · nuevo effective_rpm=%.2f",
                wait_s,
                self.effective_rpm,
            )
            return wait_s, self.effective_rpm


# --------------------------------------------------------------------------- #
# Cliente principal Nano Banana (Google AI Studio REST API)
# --------------------------------------------------------------------------- #

@dataclass
class LimitCheckReport:
    model_id: str
    display_name: str
    key_source: str
    key_masked: str
    input_token_limit: int
    output_token_limit: int
    supported_methods: List[str]
    available_image_models: List[str]
    sample_prompt_tokens: Optional[int]
    rate_limits: Dict[str, Any]
    pending_jobs: int
    warnings: List[str]

    def to_dict(self) -> Dict[str, Any]:
        return {
            "model_id": self.model_id,
            "display_name": self.display_name,
            "key_source": self.key_source,
            "key_masked": self.key_masked,
            "input_token_limit": self.input_token_limit,
            "output_token_limit": self.output_token_limit,
            "supported_methods": self.supported_methods,
            "available_image_models": self.available_image_models,
            "sample_prompt_tokens": self.sample_prompt_tokens,
            "rate_limits": self.rate_limits,
            "pending_jobs": self.pending_jobs,
            "warnings": self.warnings,
        }


class NanoBananaClient:
    """Cliente REST para generar imágenes con Nano Banana respetando límites."""

    def __init__(
        self,
        api_key: str,
        *,
        key_source: str = "env",
        model_id: str = DEFAULT_API_MODEL,
        limiter: Optional[ApiRateLimiter] = None,
        timeout: int = 180,
    ) -> None:
        self.api_key = api_key
        self.key_source = key_source
        self.model_id = resolve_api_model(model_id)
        self.limiter = limiter or ApiRateLimiter(model_id=self.model_id)
        self.timeout = int(timeout)
        self._session = requests.Session()
        self._session.headers.update({
            "x-goog-api-key": self.api_key,
            "Content-Type": "application/json",
            "User-Agent": "visual-novel-ai-nanobanana/2.0",
        })
        self._supports_seed: bool = True

    def list_image_models(self) -> List[Dict[str, Any]]:
        url = f"{API_BASE}/models"
        logger.debug("GET %s?pageSize=200", url)
        resp = self._session.get(url, params={"pageSize": 200}, timeout=min(30, self.timeout))
        logger.debug("GET /models -> HTTP %s", resp.status_code)
        if not resp.ok:
            raise classify_api_error(resp)
        models = resp.json().get("models", []) or []
        out: List[Dict[str, Any]] = []
        for m in models:
            name = str(m.get("name", ""))
            disp = str(m.get("displayName", ""))
            if any(k in (name + " " + disp).lower() for k in ("image", "banana")):
                out.append(m)
        return out

    def get_model_info(self) -> Dict[str, Any]:
        url = f"{API_BASE}/models/{self.model_id}"
        logger.debug("GET %s", url)
        resp = self._session.get(url, timeout=min(30, self.timeout))
        logger.debug("GET /models/%s -> HTTP %s", self.model_id, resp.status_code)
        if not resp.ok:
            raise classify_api_error(resp)
        return resp.json()

    def count_tokens(self, prompt: str) -> int:
        url = f"{API_BASE}/models/{self.model_id}:countTokens"
        logger.debug("POST %s (len_chars=%d)", url, len(prompt))
        payload = {"contents": [{"parts": [{"text": prompt}]}]}
        resp = self._session.post(url, json=payload, timeout=min(30, self.timeout))
        logger.debug("POST :countTokens -> HTTP %s", resp.status_code)
        if not resp.ok:
            raise classify_api_error(resp)
        total = int(resp.json().get("totalTokens", 0))
        logger.debug("countTokens resultado: %d tokens", total)
        return total

    def check_limits(
        self,
        *,
        sample_prompt: Optional[str] = None,
        pending_jobs: int = 0,
        stay_until_finish: bool = True,
    ) -> LimitCheckReport:
        """
        Verifica conectividad, clave, disponibilidad del modelo, límites de tokens
        y presupuesto RPD/RPM ANTES de lanzar la generación de imágenes.
        """
        warnings: List[str] = []
        info = self.get_model_info()
        methods = list(info.get("supportedGenerationMethods", []) or [])
        if "generateContent" not in methods:
            raise NanoBananaError(
                f"El modelo {self.model_id!r} no soporta generateContent (métodos: {methods})."
            )

        in_limit = int(info.get("inputTokenLimit", 0) or 0)
        out_limit = int(info.get("outputTokenLimit", 0) or 0)
        disp = str(info.get("displayName", self.model_id))

        available_models: List[str] = []
        try:
            for m in self.list_image_models():
                nm = str(m.get("name", "")).replace("models/", "")
                if nm:
                    available_models.append(nm)
        except Exception as exc:
            logger.debug("No se pudo listar todos los modelos de imagen: %s", exc)
            available_models = [self.model_id]

        sample_tokens: Optional[int] = None
        if sample_prompt:
            sample_tokens = self.count_tokens(sample_prompt)
            if in_limit and sample_tokens >= in_limit:
                raise NanoBananaError(
                    f"El prompt más largo ({sample_tokens} tokens) excede inputTokenLimit ({in_limit})."
                )
            if in_limit and sample_tokens > int(in_limit * 0.85):
                warnings.append(
                    f"El prompt más largo ({sample_tokens} tokens) está cerca de inputTokenLimit ({in_limit})."
                )

        rl = self.limiter.snapshot()
        rem = rl.get("rpd_remaining")
        if rem is not None and pending_jobs > 0:
            if rem == 0:
                msg = (
                    f"Cuota diaria local RPD ya agotada hoy ({rl['requests_today']}/{rl['rpd_limit']} PT)."
                )
                if stay_until_finish:
                    msg += " Con --stay-until-finish esperará al reinicio PT y continuará."
                warnings.append(msg)
            elif pending_jobs > rem:
                action = (
                    "esperará al reinicio diario PT y continuará hasta completar todas"
                    if stay_until_finish
                    else "parará limpiamente al llegar al límite"
                )
                warnings.append(
                    f"Hay {pending_jobs} imágenes pendientes y quedan {rem} del límite diario "
                    f"(--rpd {rl['rpd_limit']}); el proceso {action}."
                )

        if self.model_id == "gemini-2.5-flash-image":
            warnings.append(
                "gemini-2.5-flash-image está marcado como legado/deprecated; "
                "se recomienda gemini-nano-banana-2.1, gemini-3.1-flash-image o gemini-3-pro-image."
            )

        return LimitCheckReport(
            model_id=self.model_id,
            display_name=disp,
            key_source=self.key_source,
            key_masked=mask_key(self.api_key),
            input_token_limit=in_limit,
            output_token_limit=out_limit,
            supported_methods=methods,
            available_image_models=available_models,
            sample_prompt_tokens=sample_tokens,
            rate_limits=rl,
            pending_jobs=pending_jobs,
            warnings=warnings,
        )

    def _build_payload(
        self,
        prompt: str,
        *,
        aspect_ratio: str,
        image_size: str,
        seed: Optional[int],
        include_seed: bool,
    ) -> Dict[str, Any]:
        image_cfg: Dict[str, Any] = {"aspectRatio": aspect_ratio}
        if self.model_id in MODELS_WITH_IMAGE_SIZE and image_size:
            image_cfg["imageSize"] = image_size

        gen_cfg: Dict[str, Any] = {
            "responseModalities": ["IMAGE"],
            "imageConfig": image_cfg,
        }
        if include_seed and seed is not None:
            gen_cfg["seed"] = int(seed) % (2**31 - 1)

        return {
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": gen_cfg,
        }

    def generate_image(
        self,
        prompt: str,
        out_png: Path,
        *,
        width: int = 1024,
        height: int = 1024,
        aspect_ratio: Optional[str] = None,
        image_size: Optional[str] = None,
        seed: Optional[int] = None,
        max_retries: int = 5,
        stay_until_finish: bool = True,
        max_backoff: float = 300.0,
        wait_on_zero_limit: float = 0.0,
        env_file: Optional[Path] = None,
        on_before_daily_sleep: Optional[Callable[[], None]] = None,
    ) -> Dict[str, Any]:
        """
        Genera una imagen vía Gemini API respetando el `ApiRateLimiter`, guarda
        el PNG atómicamente en `out_png` y devuelve metadatos (sin API key).

        Si `stay_until_finish=True`, los 429/5xx/errores de red reintentan con
        backoff acotado y el límite diario RPD espera al reinicio PT en lugar de
        abortar el proceso.
        """
        ar = map_aspect_ratio(width, height, override=aspect_ratio)
        sz = map_image_size(width, height, override=image_size)
        url = f"{API_BASE}/models/{self.model_id}:generateContent"

        max_attempts = None if stay_until_finish else max(1, int(max_retries) + 1)
        attempt = 0
        last_err: Optional[Exception] = None

        while True:
            attempt += 1
            self.limiter.acquire(
                wait_on_daily_limit=stay_until_finish,
                on_before_daily_sleep=on_before_daily_sleep,
            )
            payload = self._build_payload(
                prompt,
                aspect_ratio=ar,
                image_size=sz,
                seed=seed,
                include_seed=self._supports_seed,
            )
            logger.debug(
                "POST %s (intento=%d, aspect=%s, size=%s, seed=%s, chars=%d)",
                url,
                attempt,
                ar,
                sz if self.model_id in MODELS_WITH_IMAGE_SIZE else "n/a",
                seed if self._supports_seed else "omitido",
                len(prompt),
            )

            t0 = time.monotonic()
            try:
                resp = self._session.post(url, json=payload, timeout=self.timeout)
            except requests.RequestException as exc:
                last_err = exc
                backoff = min(max_backoff, 2.0 ** min(attempt, 8))
                wait_s, eff_rpm = self.limiter.record_rate_limit(backoff, max_backoff=max_backoff)
                logger.warning(
                    "[nanobanana] Error de red (intento %d): %s -> espera %.1fs (eff_rpm=%.2f)",
                    attempt,
                    exc,
                    wait_s,
                    eff_rpm,
                )
                if max_attempts is not None and attempt >= max_attempts:
                    raise NanoBananaError(f"Error de red tras {attempt} intentos: {exc}") from exc
                continue

            elapsed_http = time.monotonic() - t0
            logger.debug(
                "Respuesta HTTP %s en %.2fs (content-length=%s)",
                resp.status_code,
                elapsed_http,
                resp.headers.get("Content-Length", "?"),
            )

            if not resp.ok:
                err = classify_api_error(resp)

                if (
                    resp.status_code == 400
                    and self._supports_seed
                    and seed is not None
                    and "seed" in str(err).lower()
                ):
                    self._supports_seed = False
                    logger.info("[nanobanana] %s no acepta 'seed'; reintentando sin seed.", self.model_id)
                    continue

                if isinstance(err, QuotaZeroError):
                    self.limiter.refund_request()
                    if wait_on_zero_limit > 0:
                        logger.warning(
                            "[nanobanana] %s -> esperando %.0fs antes de reintentar "
                            "(recargando %s por si se actualiza la clave/facturación)...",
                            err,
                            wait_on_zero_limit,
                            ENV_VAR_NAME,
                        )
                        if on_before_daily_sleep is not None:
                            try:
                                on_before_daily_sleep()
                            except Exception:
                                pass
                        self.limiter._interruptible_sleep(wait_on_zero_limit)
                        try:
                            new_key, new_src = load_aistudio_api_key(env_file=env_file)
                            if new_key != self.api_key:
                                self.api_key = new_key
                                self.key_source = new_src
                                self._session.headers["x-goog-api-key"] = new_key
                                logger.info(
                                    "[nanobanana] Clave %s recargada (%s desde %s).",
                                    ENV_VAR_NAME,
                                    mask_key(new_key),
                                    new_src,
                                )
                        except Exception as reload_exc:
                            logger.debug("No se pudo recargar %s: %s", ENV_VAR_NAME, reload_exc)
                        continue
                    raise err

                if isinstance(err, DailyQuotaExhaustedError):
                    self.limiter.refund_request()
                    if stay_until_finish:
                        self.limiter.wait_for_daily_reset(
                            str(err),
                            on_before_sleep=on_before_daily_sleep,
                        )
                        continue
                    raise err

                if isinstance(err, RateLimitError):
                    last_err = err
                    scaled_delay = max(err.retry_after, min(max_backoff, 5.0 * (1.5 ** min(attempt - 1, 8))))
                    wait_s, eff_rpm = self.limiter.record_rate_limit(
                        scaled_delay,
                        max_backoff=max_backoff,
                    )
                    logger.warning(
                        "[nanobanana] %s -> enfriamiento %.1fs (eff_rpm=%.2f, intento %d)",
                        err,
                        wait_s,
                        eff_rpm,
                        attempt,
                    )
                    if max_attempts is not None and attempt >= max_attempts:
                        raise err
                    continue

                raise err

            data = resp.json()
            candidates = data.get("candidates") or []
            if not candidates:
                block_reason = (data.get("promptFeedback") or {}).get("blockReason")
                raise ContentBlockedError(
                    f"Sin candidatos en respuesta (blockReason={block_reason!r})"
                )

            cand = candidates[0]
            finish_reason = cand.get("finishReason", "")
            parts = (cand.get("content") or {}).get("parts") or []

            image_bytes: Optional[bytes] = None
            mime_type = ""
            text_notes: List[str] = []

            for part in parts:
                if not isinstance(part, dict):
                    continue
                inline = part.get("inlineData") or part.get("inline_data")
                if isinstance(inline, dict) and inline.get("data"):
                    mime_type = str(inline.get("mimeType") or inline.get("mime_type") or "image/png")
                    image_bytes = base64.b64decode(inline["data"])
                    break
                if part.get("text"):
                    text_notes.append(str(part["text"]).strip())

            if not image_bytes:
                note = f" · texto={text_notes[0][:160]!r}" if text_notes else ""
                raise ContentBlockedError(
                    f"La respuesta no incluyó imagen (finishReason={finish_reason!r}{note})"
                )

            out_png.parent.mkdir(parents=True, exist_ok=True)
            with Image.open(io.BytesIO(image_bytes)) as decoded:
                img_size_px = decoded.size
                img_mode = decoded.mode
                decoded.save(out_png, format="PNG")

            usage = data.get("usageMetadata") or {}
            snap = self.limiter.snapshot()
            logger.debug(
                "Imagen guardada %s (%dx%d %s, mime=%s, finish=%s, tokens=%s, req_hoy=%d)",
                out_png,
                img_size_px[0],
                img_size_px[1],
                img_mode,
                mime_type,
                finish_reason,
                usage.get("totalTokenCount"),
                snap["requests_today"],
            )
            return {
                "api_model": self.model_id,
                "aspect_ratio": ar,
                "image_size": sz if self.model_id in MODELS_WITH_IMAGE_SIZE else None,
                "mime_type": mime_type,
                "dimensions": list(img_size_px),
                "mode": img_mode,
                "finish_reason": finish_reason,
                "usage": usage,
                "effective_rpm": snap["effective_rpm"],
                "requests_today": snap["requests_today"],
            }


# --------------------------------------------------------------------------- #
# CLI independiente para comprobar límites
# --------------------------------------------------------------------------- #

def configure_standalone_logging(level_name: str = "DEBUG") -> None:
    level = getattr(logging, level_name.upper(), logging.DEBUG)
    logging.basicConfig(
        level=level,
        format="%(asctime)s [%(levelname)-5s] [%(name)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        stream=sys.stdout,
        force=True,
    )
    logging.getLogger("urllib3").setLevel(logging.WARNING)
    logging.getLogger("PIL").setLevel(logging.WARNING)


def main(argv: Optional[List[str]] = None) -> int:
    p = argparse.ArgumentParser(
        description="Comprueba clave AISTUDIO_API_KEY (.env), modelos Nano Banana y límites.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    p.add_argument(
        "--api-model",
        "--nanobanana-model",
        "--inner-model",
        dest="api_model",
        default=DEFAULT_API_MODEL,
        help="modelo interno Nano Banana (2.1, flash, flash-lite, lite, pro, 2.5 o ID gemini-...)",
    )
    p.add_argument("--env-file", default=None, help="ruta explícita al archivo .env")
    p.add_argument("--rpm", type=float, default=10.0, help="límite RPM/IPM a respetar")
    p.add_argument("--rpd", type=int, default=1000, help="límite diario RPD (0 = sin límite local)")
    p.add_argument("--state-file", default=None, help="ruta opcional a _rate_state.json")
    p.add_argument("--sample-prompt", default="A dark fantasy medieval village at dawn, oil painting.",
                   help="prompt de prueba para :countTokens (gratuito)")
    p.add_argument("--check-limits", action="store_true",
                   help="verifica clave, modelo y límites (acción por defecto)")
    p.add_argument("--log-level", default="DEBUG", choices=["DEBUG", "INFO", "WARNING", "ERROR"],
                   help="nivel de logging")
    args = p.parse_args(argv)

    configure_standalone_logging(args.log_level)

    api_key, source = load_aistudio_api_key(
        env_file=Path(args.env_file) if args.env_file else None
    )
    model_id = resolve_api_model(args.api_model)
    limiter = ApiRateLimiter(
        rpm=args.rpm,
        rpd=args.rpd,
        state_path=Path(args.state_file) if args.state_file else None,
        model_id=model_id,
    )
    client = NanoBananaClient(api_key, key_source=source, model_id=model_id, limiter=limiter)
    report = client.check_limits(sample_prompt=args.sample_prompt)

    logger.info("API Key            : %s (origen: %s)", report.key_masked, report.key_source)
    logger.info("Modelo seleccionado: %s (%s)", report.model_id, report.display_name)
    logger.info("Límites de tokens  : input=%d · output=%d", report.input_token_limit, report.output_token_limit)
    logger.info("Prompt prueba      : %s tokens", report.sample_prompt_tokens)
    logger.info("Modelos disponibles: %s", ", ".join(report.available_image_models))
    rl = report.rate_limits
    logger.info(
        "Rate limiter       : RPM=%s · RPD hoy (%s PT)=%d/%s",
        rl["configured_rpm"],
        rl["pacific_date"],
        rl["requests_today"],
        rl["rpd_limit"] or "ilimitado",
    )
    for w in report.warnings:
        logger.warning("%s", w)
    return 0


if __name__ == "__main__":
    sys.exit(main())
