# Render de imágenes por escena y personajes FG — Ceniza y Corona

Pipeline completo en Python para renderizar **todo el esquema de `prompts.json`**
(18 personajes foreground transparentes + 222 escenas = **240 prompts**) usando
`/home/erickfmm/programas/stable-diffusion.cpp/build/bin/sd-cli`, primero con
**Qwen-Image-2.1-Turbo (`Q8_0`)** y después con **MiniMax-H3-Image (`Q8_0`)**,
generando automáticamente los *contact sheets* al terminar cada modelo.

## Archivos

- `prompts.json` — Esquema completo: `characters` (**18 personajes FG**) + `images` (**222 escenas**).
- `batch_render.py` — Orquestador por lotes (por defecto corre `qwen` -> contact sheet -> `minimax` -> contact sheet; con `--model nanobanana` usa la ruta API de Google AI Studio).
- `model_downloader.py` — Servicio de descarga resumible desde Hugging Face (verifica tamaños / SHA-256, sin duplicar caché).
- `nanobanana_api.py` — Cliente Google AI Studio (Gemini API) para Nano Banana (`AISTUDIO_API_KEY` en `.env`) con chequeo previo de límites y rate-limiter adaptativo RPM/RPD.
- `transparency.py` — Envoltorio de prompts RGBA/croma verde y verificación/extracción de transparencia para personajes FG.
- `contact_sheet.py` — Generador de hojas de contactos (con damero en miniaturas RGBA para validar transparencia).

## Uso rápido

Basta con ejecutar `batch_render.py` sin argumentos desde cualquier carpeta:

```bash
# Flujo completo: descarga pesos Q8_0 si faltan -> Qwen + contact sheet -> MiniMax + contact sheet
python3 guion/render/batch_render.py
```

Para comprobar todo antes de descargar o renderizar:

```bash
# Ver qué pesos descargaría, URLs exactas y espacio libre (NO descarga nada)
python3 guion/render/model_downloader.py --check

# Simular el lote completo (NO descarga ni ejecuta sd-cli)
python3 guion/render/batch_render.py --dry-run

# Descargar los pesos Q8_0 por adelantado cuando quieras
python3 guion/render/batch_render.py --download-only
```

## Estructura de salida

Por defecto (`--out-dir guion/render/renders`), cada modelo guarda sus resultados en su propia carpeta:

```text
guion/render/renders/
├── qwen/
│   ├── fg/<personaje>/<personaje>-v01.png      # PNG RGBA transparente (nativo Qwen-Image-2.1 + verificación)
│   ├── <scene-id>/<scene-id>-v01.png           # Escenas del guion
│   ├── _contact_sheets/                        # Generado automáticamente al terminar Qwen
│   ├── _summary.json
│   └── batch_render.log.jsonl
├── minimax/
│   ├── fg/<personaje>/<personaje>-v01.png      # PNG RGBA transparente (croma #00FF00 + rembg/despill)
│   ├── <scene-id>/<scene-id>-v01.png
│   ├── _contact_sheets/                        # Generado automáticamente al terminar MiniMax
│   ├── _summary.json
│   └── batch_render.log.jsonl
└── _batch_summary.json
```

## Modelos y pesos Q8_0 por defecto

Los pesos se descargan bajo `guion/render/models/<modelo>/` (configurable con `--models-dir`):

### 1. `qwen` — Qwen-Image-2.1-Turbo (`abenzerps/Qwen-Image-2.1-Turbo-Quantized`, base `Qwen/Qwen-Image-2.1-Turbo`)
- **DiT (`Q8_0`)**: `qwen-image-2.1-turbo-Q8_0.gguf` (7.16 GiB · LPIPS 0.0351 vs BF16, PSNR 30.34 dB)
- **Text Encoder (8-bit)**: `text_encoders/qwen3vl_8b_int8_convrot.safetensors` (8.71 GiB)
- **VAE**: `vae/qwen_image_2.1_vae_bf16.safetensors` (644 MiB)
- **Parámetros optimizados (`sd-cli`)**:
  `--sigmas qwen-image-2.1-turbo --steps 8 --cfg-scale 1.0 --sampling-method euler --rng cpu --flash-attn auto --mmap -t <cores_fisicos>`
- **Transparencia FG**: usa el envoltorio RGBA oficial (`This is an RGBA image with transparency. ... The image has alpha channel and the background is transparent.`) + verificación automática de canal alfa (y fallback si saliera opaco).

### 2. `minimax` — MiniMax-H3-Image (`unsloth/MiniMax-H3-Image-GGUF`, base `MiniMaxAI/MiniMax-H3-Image`)
- **DiT (`Q8_0`)**: `minimax_h3_image_pruned-Q8_0.gguf` (20.51 GiB · LPIPS 0.083 vs BF16, PSNR 26.8 dB)
- **Text Encoder**: `qwen3vl_32b_minimax_h3-Q4_K_M.gguf` desde `unsloth/MiniMax-H3-GGUF` (16.97 GiB; opcional `--minimax-llm int8_convrot` de `Comfy-Org/MiniMax-H3-Image`)
- **VAE**: `vae/diffusion_pytorch_model.safetensors` desde `MiniMaxAI/MiniMax-H3-Image` (2.18 GiB, FP32 oficial; opcional `--minimax-vae fp16`)
- **Parámetros optimizados (`sd-cli`)**:
  `--sigmas minimax-h3-image --steps 6 --cfg-scale 1.0 --sampling-method euler --rng cpu --flash-attn auto --mmap -t <cores_fisicos>` (sin `--negative-prompt`, no soportado por MiniMax-H3-Image)
- **Transparencia FG**: aplica prompting agresivo exclusivo de MiniMax para estudio croma `#00FF00` (front-loading + contorno opaco nítido + huecos interiores en `#00FF00`) y convierte el PNG a RGBA con nuestro motor VFX integrado (Vlahos + BT.709 YCbCr, vaciado de huecos interiores, Matte Choke, Guided Filter, despill Rec.709, limpieza de ringing magenta VAE y descontaminación de bordes Nuke `EdgeExtend`; también post-procesa `rembg` si está instalado). Soporta `--reclean-fg` para relimpiar renders previos sin volver a generarlos.

### 3. `nanobanana` — Ruta alternativa vía API Google AI Studio (`--model nanobanana`)

Ruta separada que **solo se ejecuta cuando pasas explícitamente `--model nanobanana`** (no interfiere con la ejecución por defecto `qwen` → `minimax`).

- **Clave**: lee `AISTUDIO_API_KEY` desde `.env` (raíz del repo, `guion/render/.env` o `--env-file`). `.env` está protegido en `.gitignore`.
- **Selector de modelo interno** (`--inner-model` / `--api-model` / `--nanobanana-model` o sufijo `--model nanobanana:<alias>`):
  - `2.1` / `nanobanana` *(default)* → `gemini-nano-banana-2.1` (Nano Banana 2.1)
  - `flash` / `2` / `nanobanana2` → `gemini-3.1-flash-image` (Nano Banana 2 Flash)
  - `flash-preview` → `gemini-3.1-flash-image-preview`
  - `flash-lite` / `lite` → `gemini-3.1-flash-lite-image` (Nano Banana 2 Lite)
  - `pro` / `3-pro` → `gemini-3-pro-image` (Nano Banana Pro)
  - `pro-preview` → `gemini-3-pro-image-preview`
  - `2.5` / `flash-2.5` / `1` / `legacy` → `gemini-2.5-flash-image`
  - O cualquier ID directo de AI Studio (ej. `gemini-3-pro-image`).
- **Comprobación previa, respeto de límites y ejecución continua hasta terminar**:
  1. Antes de generar imágenes, verifica la clave, disponibilidad del modelo, `inputTokenLimit`/`outputTokenLimit`, cuenta los tokens del prompt más largo (`:countTokens`, gratuito) y revisa el presupuesto diario persistente (`_rate_state.json`, reiniciado a medianoche Pacific Time).
  2. Respeta `--rpm` (ventana móvil de 60s + espaciado suave) y `--rpd` (tope diario local).
  3. **Permanece ejecutándose hasta terminar** (`--stay-until-finish`, activo por defecto):
     - Ante `HTTP 429` transitorio (RPM/IPM) o `5xx`/red: respeta `retryDelay`/`Retry-After` + backoff acotado (`--max-backoff`, default 300s) y reduce adaptativamente el RPM sin abortar el lote.
     - Ante límite diario `RPD` (local o `PerDay` de la API): actualiza los contact sheets parciales, espera hasta la próxima medianoche Pacific Time (+90s) y reanuda automáticamente hasta completar el 100% (puedes usar `--stop-on-daily-limit` si prefieres que salga al agotar el día).
  4. **Reanudación tras error de cuota 0 (`limit: 0`)**:
     - Conserva intactas todas las imágenes ya generadas, limpia cualquier `.tmp.png`, guarda `_resume_info.json` y `_contact_sheets/` con el avance y permite **reanudar exactamente donde quedó** relanzando el mismo comando una vez habilitada la facturación/cuota.
     - Si además pasas `--wait-on-zero-limit 300` (en segundos), el proceso permanece vivo en espera, recarga `.env` en cada intento (por si actualizas `AISTUDIO_API_KEY` o activas billing) y continúa automáticamente.
- **Logging estándar (`logging`)**: todos los scripts usan el módulo estándar `logging` de Python, en nivel **`DEBUG` por defecto** (`--log-level DEBUG|INFO|WARNING|ERROR`), con vaciado inmediato de buffer por línea para ver el progreso en tiempo real bajo `nohup`.
- **Salida**: `guion/render/renders/nanobanana/` (personajes FG transparentes en `fg/<personaje>/` + escenas + `_contact_sheets/` automático).

```bash
# Comprobar límites primero (0 coste, no genera imágenes)
python3 guion/render/batch_render.py --model nanobanana --inner-model flash --check-limits
python3 guion/render/batch_render.py --model nanobanana:pro --check-limits

# Simular lote Nano Banana sin llamar a generateContent
python3 guion/render/batch_render.py --model nanobanana --inner-model pro --dry-run --variants 1

# Cambiar modelo interno (flash, pro, lite, 2.1...) respetando límites hasta terminar
python3 guion/render/batch_render.py --model nanobanana --inner-model flash --rpm 10 --rpd 1000
python3 guion/render/batch_render.py --model nanobanana --inner-model pro --rpm 5 --rpd 1000
python3 guion/render/batch_render.py --model nanobanana:lite --rpm 15 --rpd 1000
```

### Ejecución en segundo plano con `nohup` (log personalizado, p. ej. `gemini.nohup.out`)

Recomendado para lotes completos que se quedan corriendo hasta terminar (incluyendo esperas de cuota o reinicios diarios):

```bash
# Lanzar en segundo plano con logging DEBUG sin buffer hacia gemini.nohup.out
PYTHONUNBUFFERED=1 nohup python3 -u guion/render/batch_render.py \
  --model nanobanana \
  --inner-model flash \
  --rpm 10 \
  --rpd 1000 \
  --log-level DEBUG \
  > gemini.nohup.out 2>&1 &

# Ver el PID y seguir el log en tiempo real
echo $!
tail -f gemini.nohup.out

# Con Nano Banana Pro + espera/recarga de .env si aparece limit: 0
PYTHONUNBUFFERED=1 nohup python3 -u guion/render/batch_render.py \
  --model nanobanana:pro \
  --rpm 5 \
  --rpd 500 \
  --wait-on-zero-limit 300 \
  --log-level DEBUG \
  > gemini.nohup.out 2>&1 &

# Detener limpiamente conservando lo ya generado (y reanudar luego con el mismo comando)
kill -TERM <PID>
```

## Ejemplos útiles

```bash
# Renderizar solo personajes FG transparentes (ambos modelos, 1 variante)
python3 guion/render/batch_render.py --only fg --variants 1

# Renderizar solo el arco 0 con ambos modelos
python3 guion/render/batch_render.py --arco 0 --variants 1

# Solo un modelo (ej. qwen) y guardar en ./qwen/ directamente
python3 guion/render/batch_render.py --models qwen --out-dir .

# Si hay poca RAM al usar MiniMax Q8_0, descargar el text encoder desde disco tras codificar
python3 guion/render/batch_render.py --models minimax --params-backend te=disk

# Comprobar transparencia de todos los PNG generados en fg/
python3 guion/render/transparency.py --check guion/render/renders/qwen/fg
python3 guion/render/transparency.py --check guion/render/renders/minimax/fg

# Estado de avance de un modelo sin regenerar hojas
python3 guion/render/contact_sheet.py --renders guion/render/renders/qwen --status
```
