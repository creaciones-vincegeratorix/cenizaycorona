# Render de imágenes por escena — Ceniza y Corona

Dos archivos:

- `prompts.json` — **222 prompts** (uno o más por escena/subescena) con personajes, fondo,
  colores, composición, luz y estilo detallados.
- `batch_render.py` — lanza `sd-cli` en **CPU**, por lotes, en paralelo, con reanudación.

> **Reglas de contenido aplicadas en los prompts:** las escenas de violencia sexual y contra
> menores **no se representan**. Se resuelven con composiciones simbólicas (una corona de
> papel sola, una cama vacía, una puerta cerrada, una lámpara apagada, un juguete).
> Sin desnudez, sin sexualización, sin gore. El horror es atmosférico.

## Convención de IDs

`a{arco}-e{escena}-s{subescena}-{nombre}`

Ejemplos:

| id | significado |
|---|---|
| `a0-e1.1-s1-celda-numero-4` | arco 0, escena 1.1, subescena 1 |
| `a3-e4.4-s2-mentira` | arco 3, escena 4.4 (variante B), subescena 2 |
| `a6c-e3.1-s1-la-tienda-despacio` | final 6c, escena 3.1 |

Cada imagen se guarda en `renders/<id>/<id>.png` junto a `<id>.json` con el prompt y el comando.
Con varias variantes, dentro de la misma carpeta: `renders/<id>/<id>-v01.png`, `<id>-v02.png`, …

## Reparto por arco

| arco | prompts |
|---|---|
| 0 Introducción | 12 |
| 1 Un nuevo mundo | 30 |
| 2 Escape | 35 |
| 3 Viaje al continente demoníaco | 31 |
| 4 Logro ser el señor demonio | 23 |
| 5 Guerra contra los humanos | 20 |
| 6 Overlord (final) | 14 |
| 6b Héroe victoria (final) | 22 |
| 6c Héroe muere y paz (final) | 17 |
| 7 Finales malos | 18 |
| **Total** | **222** |

## Uso

```bash
# Lote completo, 2 workers en CPU, reanudable
python3 batch_render.py --sd-cli ./build/bin/sd-cli --json prompts.json \
    --out-dir renders --workers 2

# Probar qué se ejecutaría, sin ejecutar
python3 batch_render.py --sd-cli ./build/bin/sd-cli --json prompts.json --dry-run

# Solo el arco 3
python3 batch_render.py --sd-cli ./build/bin/sd-cli --json prompts.json --arco 3

# Solo unas imágenes concretas
python3 batch_render.py --sd-cli ./build/bin/sd-cli --json prompts.json \
    --ids a0-e1.1-s1-celda-numero-4 a6c-e4.5-s1-la-firma

# Otro modelo (MiniMax-H3)
python3 batch_render.py --sd-cli ./build/bin/sd-cli --json prompts.json --preset minimax

# Parar limpio a las 8 horas y reanudar después con el mismo comando
python3 batch_render.py --sd-cli ./build/bin/sd-cli --json prompts.json --max-runtime 8h
```

## Parámetros opcionales

Todo lo del CLI sobrescribe el preset y el JSON por entrada.

| flag | qué hace |
|---|---|
| `--preset {qwen-turbo,minimax}` | plantilla de flags de `sd-cli` (ver abajo) |
| `--model/--llm/--vae/--sigmas` | rutas de pesos y tabla de sigmas |
| `--steps --cfg-scale --sampling-method` | muestreo |
| `--width --height` | tamaño de lienzo |
| `--seed` | semilla fija para todas (por defecto, semilla derivada del id) |
| `--extra-args` | cualquier flag extra para `sd-cli` |
| `--ids`, `--arco`, `--limit`, `--shuffle` | selección del lote |
| `--workers` | paralelismo (CPU: 1-2) |
| `--timeout`, `--retry` | robustez por imagen |
| `--variants`, `--variant-index` | semillas por prompt y selección de una sola variante |
| `--overwrite` | re-renderizar lo ya existente |
| `--max-runtime` | corte limpio (`90s`, `45m`, `8h`, `2d`, `8h30m`) |
| `--verbose` | guarda stdout/stderr de `sd-cli` en el `.json` de cada imagen |
| `--log-file` | registro JSONL (por defecto `batch_render.log.jsonl`) |

## Presets

**`qwen-turbo`** — Qwen-Image-2.1-Turbo (`abenzerps/Qwen-Image-2.1-Turbo-Quantized`)

```
sd-cli --diffusion-model models/qwen-image-2.1-turbo-Q4_K_M.gguf \
  --llm models/qwen3vl_8b_int8_convrot.safetensors \
  --vae models/qwen_image_2.1_vae_bf16.safetensors \
  --sigmas qwen-image-2.1-turbo --steps 8 --cfg-scale 1.0 --sampling-method euler \
  --width 1024 --height 1024 --seed 42 --offload-to-cpu -p "<prompt>" -o out.png
```

**`minimax`** — MiniMax-H3-Image (`unsloth/MiniMax-H3-Image-GGUF`)

```
sd-cli --diffusion-model minimax_h3_image_pruned-UD-Q4_K_XL.gguf \
  --vae diffusion_pytorch_model.safetensors \
  --llm qwen3vl_32b_minimax_h3-Q4_K_M.gguf \
  -p "<prompt>" -W 1024 -H 1024 --cfg-scale 1.0 --steps 6 --sampling-method euler \
  --sigmas minimax-h3-image --rng cpu -o out.png
```

Las rutas de pesos se pueden cambiar desde el CLI o sobrescribir el preset en `prompts.json`
(clave `presets`). Para usar `--negative-prompt` se añade `negative_prompt` a la entrada del
prompt; para desactivar el reescritor LLM, pasar `--llm ""`.

## Variantes

Por defecto cada prompt se renderiza con **3 semillas** (`defaults.variants` en el JSON):
`<id>-v01.png`, `<id>-v02.png`, `<id>-v03.png`. Sirve para escanear semillas antes de
comprometer un día entero de CPU.

```bash
# Barrido rápido de semillas: 4 variantes a media resolución
python3 batch_render.py --sd-cli ./build/bin/sd-cli --json prompts.json \
    --arco 0 --variants 4 --width 512 --height 512 --workers 2

# Una sola variante (para repartir el lote entre máquinas o entre días)
python3 batch_render.py --sd-cli ./build/bin/sd-cli --json prompts.json --variant-index 1
python3 batch_render.py --sd-cli ./build/bin/sd-cli --json prompts.json --variant-index 2

# Lote definitivo sin variantes
python3 batch_render.py --sd-cli ./build/bin/sd-cli --json prompts.json --variants 1
```

Semillas: si hay semilla fija (JSON, `--seed`), las variantes son `seed`, `seed+1`, `seed+2`…
(por defecto 42, 43, 44). Sin semilla fija, cada variante sale de un hash estable del id,
de modo que siempre es reproducible.

## Contact sheet

`contact_sheet.py` compone hojas de miniaturas etiquetadas para revisar el lote de un vistazo.

```bash
# Estado del lote (sin dibujar)
python3 contact_sheet.py --json prompts.json --renders renders --status

# Plan de rodaje completo: una celda por prompt aunque aún no haya renders
python3 contact_sheet.py --json prompts.json --renders renders --out-dir preview --variants 1

# Contact sheet real, agrupado por arco, con caja de posición donde falte
python3 contact_sheet.py --json prompts.json --renders renders --out-dir renders/_contact_sheets

# Comparar las variantes de un prompt (fila = prompt, columna = variante)
python3 contact_sheet.py --json prompts.json --renders renders --layout variations \
    --ids a0-e1.1-s1-celda-numero-4 --variants 4
```

| flag | qué hace |
|---|---|
| `--layout {grid,variations}` | rejilla general o comparación de semillas por prompt |
| `--group-by {arco,escena,none}` | cómo se parte en hojas (una hoja/página por grupo) |
| `--cols --rows --thumb-w --thumb-h` | retícula y tamaño de miniatura (letterbox, sin deformar) |
| `--missing {placeholder,skip}` | caja de posición marcada `pendiente`, u omitir |
| `--variants` | nº de columnas en `variations` |
| `--ids`, `--arco` | filtrar |
| `--index` | JSON índice de hojas (`contact_sheet_index.json`) |

Sale `sheet_arco-<n>_p<NN>.png` por página y `var_<id>.png` por prompt en modo variaciones.

## Ejecución larga

- **Reanudable**: si `renders/<id>/<id>.png` existe y no está vacío, se salta.
- **Reintentos**: `--retry` (por defecto 1) y `--timeout` por imagen.
- **Corte limpio**: `--max-runtime` o Ctrl-C cancelan lo pendiente y conservan lo hecho.
- **Registro**: cada resultado se añade a `batch_render.log.jsonl` y al final se escribe
  `renders/_summary.json`. Relanzar el mismo comando reintenta solo las fallidas.
