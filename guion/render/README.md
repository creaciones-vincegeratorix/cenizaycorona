# Render de imágenes por escena y personajes FG — Ceniza y Corona

Pipeline completo en Python para renderizar **todo el esquema de `prompts.json`**
(18 personajes foreground transparentes + 222 escenas = **240 prompts**) usando
`/home/erickfmm/programas/stable-diffusion.cpp/build/bin/sd-cli`, primero con
**Qwen-Image-2.1-Turbo (`Q8_0`)** y después con **MiniMax-H3-Image (`Q8_0`)**,
generando automáticamente los *contact sheets* al terminar cada modelo.

## Archivos

- `prompts.json` — Esquema completo: `characters` (**18 personajes FG**) + `images` (**222 escenas**).
- `batch_render.py` — Orquestador por lotes (por defecto corre `qwen` -> contact sheet -> `minimax` -> contact sheet).
- `model_downloader.py` — Servicio de descarga resumible desde Hugging Face (verifica tamaños / SHA-256, sin duplicar caché).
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
- **Transparencia FG**: aísla el personaje sobre pantalla verde croma `#00FF00` sin sombras y convierte el PNG a RGBA transparente con `rembg` (si está instalado) o con el motor integrado de Pillow (flood-fill desde bordes + despill de verde + suavizado de contorno).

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
