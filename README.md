# Visual Novel AI

Novela visual hecha con [Ren'Py](https://www.renpy.org) 8.6. Este repositorio contiene
**sólo el proyecto** (guion, assets y configuración): el motor Ren'Py y todo el
toolchain de compilación (JDK, Android SDK) viven dentro de imágenes Docker, así
que en el host sólo necesitas Docker y `build.sh`.

## Requisitos

- Docker (daemon en ejecución y tu usuario en el grupo `docker`)
- `bash` y `sed` (estándar en Linux)
- Opcional: `adb` (Android platform-tools) para `--install`
- Opcional: GitHub CLI (`gh`) autenticada para publicar releases (`--release`)

## Primer uso

```bash
./build.sh --target android --abis "arm64-v8a"
```

La primera vez se construye la imagen Docker automáticamente (~2.5 GB de
descarga) y se generan las claves de firma locales (`android.keystore` y
`bundle.keystore`, no se suben al repositorio).

## build.sh

```
./build.sh --target android|windows|linux|desktop|web|all [opciones]
```

| Objetivo | Produce |
|---|---|
| `android` | APK(s) Android; por defecto uno por ABI: `arm64-v8a` + `armeabi-v7a` |
| `windows` | ZIP para Windows x86_64 |
| `linux` | TAR.BZ2 para Linux x86_64 |
| `desktop` | ZIP `pc` combinado (Windows x64 + Linux x64) |
| `web` | Sitio estático + ZIP (novela visual HTML/JS) para GitHub Pages u otro hosting |
| `all` | desktop + android + web |

Opciones principales (lista completa en `./build.sh --help`):

| Opción | Descripción |
|---|---|
| `--abis "arm64-v8a armeabi-v7a x86_64"` | ABIs del APK Android |
| `--combined` | Un solo APK con todas las ABIs (universal si no hay `--abis`) |
| `--aab` | Bundle `.aab` para Google Play |
| `--package-name com.x.juego` | Cambia el applicationId en `android.json` |
| `--version X.Y` | Fija la versión en `options.rpy` y `android.json` |
| `--lint` | Lint de Ren'Py antes de compilar |
| `--test` | Smoke test headless (testsuite `smoke`) antes de compilar |
| `--install` | Instala el APK vía `adb` (dispositivo conectado al host) |
| `--clean` | Borra `build-output/` antes de compilar |
| `--assets-only` | Sólo comprime los assets a `game/` (sin compilar) |
| `--clean-assets` | Regenera todos los assets aunque estén al día |
| `--skip-assets` | No toca los assets (usa los ya generados en `game/`) |
| `--release [TAG]` | Compila y publica tag + GitHub Release con los artefactos |
| `--notes FILE` | Resumen de novedades (Markdown) para las notas de release |
| `--renpy-version 8.5.3` | Cambia la versión del SDK (reconstruye imagen) |
| `--rebuild-image` / `--no-cache` | Control de las imágenes Docker |
| `--shell` | Shell bash dentro de la imagen del target (debug) |

Las salidas quedan en `build-output/<target>/`.

## Versión web (sitio estático)

`./build.sh --target web` genera una versión jugable en el navegador, con un
motor web propio tipo Tuesday JS (HTML/CSS/JS sin dependencias, sin build de
front-end). El guion de `game/` se compila a datos que ese motor interpreta
(labels, `call`/`return`, `while`, decisiones, variables y traducciones ES/EN/JA),
y los assets se convierten a formatos web:

| Contenido | Formato en la web |
|---|---|
| Escenas y menú (5 conjuntos) | WebP a `IMG_SIZE` (720p por defecto) y `JPG_QUALITY` (85) |
| Miniaturas de la galería | WebP 480×270 |
| Sprites FG estáticos | WebP con alfa |
| Sprites FG animados | Un único WebP animado por personaje |
| Música (48 pistas) | Opus a `OPUS_BITRATE` (96k) |
| Vídeos (intro, promo, finales) | WebM VP9 + Opus (copia del ya preparado) |
| Fuentes Noto Sans JP | WOFF2 con sólo los glifos usados |

Incluye la misma funcionalidad que el juego: selector de idioma, menú principal
con vídeo promocional, diálogo con menú rápido, decisiones, tarjetas de capítulo,
cinemáticas omisibles, guardar/cargar (páginas, Auto y Rápidos), preferencias,
historial persistente con «Ir a esta línea», rollback, omisión y auto-avance,
galería desbloqueable, sala de música y el selector de conjunto de imágenes
(Nano Banana por defecto, MiniMax, Qwen v1/v2/v3, con respaldo automático).
El progreso y las partidas se guardan en `localStorage` del navegador.

Salidas (en `build-output/web/`):

- `cenizaycorona/` — el sitio listo para publicar (index.html, assets/, data/).
- `VisualNovelAI-<versión>-<720p|1080p>-web.zip` — el mismo sitio comprimido; con
  `--release` se publica junto al resto de artefactos.
- `build-report.json` — tamaños, cobertura del guion y avisos de traducción.

El conversor valida antes de generar: sintaxis soportada (falla indicando
archivo y línea si aparece algo nuevo), destinos de `call`/`jump`, assets
presentes, cobertura de traducciones y un recorrido headless del guion que debe
alcanzar las 222 escenas, las 46 decisiones y los 9 finales.

También puedes usarlo sin Docker ni build.sh (Python 3 + Pillow + ffmpeg):

```bash
python3 tools/build_web.py                          # 720p, WebP 85 %, Opus 96k
python3 tools/build_web.py --size 720,1080          # las dos ediciones
python3 tools/build_web.py --serve                  # probar en local (subruta incluida)
python3 tools/build_web.py --smoke                  # + smoke test en Chromium (Playwright)
python3 tools/build_web.py --sets nanobanana,minimax,qwen-v1 --opus-bitrate 64k
python3 tools/build_web.py --legacy-media           # + AAC/MP4 para Safari/iOS antiguos
```

Para publicarlo en `erickfmm.github.io/juegos/visualnovel/cenizaycorona/`, copia
el **contenido** de `build-output/web/cenizaycorona/` a esa carpeta del
repositorio de Pages y haz commit. Todas las rutas son relativas, así que sirve
bajo cualquier subruta (o incluso abriendo `index.html` desde el disco).

Compatibilidad: Chrome/Edge/Firefox/Safari recientes. La música Opus en Ogg
requiere Safari 18.4+ (iOS 18.4+) y los vídeos WebM requieren Safari 16+ / iOS
17.4+; para dispositivos más antiguos genera también el respaldo con
`--legacy-media`. Los navegadores exigen un gesto del usuario antes de sonar:
la música arranca con el primer clic o tecla.

## Assets generados (imágenes, música Opus y videos)

Antes de compilar, `build.sh` comprime las fuentes de `guion/` dentro de la
imagen Docker `vnai-renpy-assets` y las copia a `game/`. **Estos archivos
generados no se suben a git**: se regeneran en cada compilación.

| Origen | Destino en `game/` | Formato |
|---|---|---|
| `guion/render/renders/<modelo>/…` | `images/renders/<conjunto>/<escena>/<escena>.jpg` | JPEG 720p (1280×720 máx., 85 %) |
| `guion/render/renders/<modelo>/fg/<pj>/…` | `images/renders/<conjunto>/fg/<pj>/<pj>.png` | PNG 720p con alfa (pngquant + optipng) |
| `guion/render/renders/00-menu-principal.jpeg` | `images/gui/main_menu_bg.jpg` | JPEG 1280×720 (85 %) |
| `guion/bgm/*.mp3` | `audio/bgm/<nombre>.opus` | Opus (48 pistas) |
| `guion/videos/*.mp4` | `videos/<nombre>.webm` | WebM 720p (VP9 + Opus) |

Se preparan los conjuntos en orden de prioridad y respaldo automático:
**nanobanana** (por defecto) → **minimax** → **qwen-v1** → **qwen-v2** → **qwen-v3**.
El jugador los cambia en tiempo real en Preferencias → «Conjunto de imágenes».

Parámetros tuneables por variable de entorno (o flags de
`tools/prepare_assets.py`):

| Variable | Default | Descripción |
|---|---|---|
| `IMG_SIZE` | `720` | Altura 720p (1280×720 escenas/menú, 720×720 sprites FG) |
| `JPG_QUALITY` | `85` | Calidad JPEG de las escenas y menú (1-100) |
| `PNG_QUALITY` | `70-85` | Rango de calidad `pngquant` de los sprites FG |
| `OPUS_BITRATE` | `96k` | Bitrate Opus de la música BGM y audio de video |
| `VIDEO_CRF` | `32` | Calidad VP9 CRF de los videos WebM |
| `ASSETS_JOBS` | nº de CPU | Procesos de compresión en paralelo |

```bash
# Regenerar todos los assets a 1024 px y máxima calidad JPEG:
IMG_SIZE=1024 JPG_QUALITY=95 ./build.sh --assets-only --clean-assets
```

## Publicar una release

Todo en local (nunca en CI/CD); requiere GitHub CLI (`gh`) autenticada:

```bash
./build.sh --target all --release v0.0.2-pre --notes mis-notas.md
```

Esto comprime los assets, compila desktop + Android + web, crea el tag anotado,
redacta `build-output/release-notes-<tag>.md` (aviso de pre-release, resumen
de `--notes`, **detalle de los commits asociados** desde el tag anterior y
tabla de artefactos con SHA-256) y publica una GitHub Release con todos los
artefactos adjuntos. El tag por defecto es `v<config.version>`. Si la release
ya existe en GitHub, `--release` actualiza sus artefactos y notas en su lugar
(útil tras corregir bugs sin publicar otra versión).

## Estructura del proyecto

```
game/
  script.rpy          ← guion (edítalo o divídelo en varios .rpy)
  gui.rpy             ← variables y estilos de la interfaz
  screens.rpy         ← pantallas (menús, diálogo, opciones…)
  options.rpy         ← config del juego y de compilación
  test_smoke.rpy      ← prueba automatizada headless
  images/bg|chars|fg/ ← fondos, personajes, foregrounds
  audio/bgm|sfx|voice/← música, efectos, voces
android.json          ← configuración Android (package, versión, orientación…)
android-icon_*.png    ← icono adaptativo Android (432x432)
docker/Dockerfile     ← imágenes: renpy-desktop, renpy-android y renpy-assets
build.sh              ← CLI de compilación (assets → build → release)
tools/prepare_assets.py ← compresión de renders y BGM a game/ (en Docker)
tools/build_web.py    ← CLI de la versión web (sitio estático + zip)
tools/webexport/      ← conversor: parser Ren'Py, Python→JS, assets y validación
tools/web/            ← motor web (HTML/CSS/JS) que se copia al sitio generado
guion/                ← guion, prompts y renders fuente (no van al juego tal cual)
```

## Instalar en Android (Redmi 14C y similares)

```bash
# APK optimizado para dispositivos arm64 modernos:
./build.sh --target android --abis "arm64-v8a"
adb install -r build-output/android/VisualNovelAI-*-arm64-v8a.apk
# o sin adb: copia el APK al teléfono y ábrelo (activa "orígenes desconocidos").
```

- `arm64-v8a` → Android 6+ de 64 bits (HyperOS 3 / Android 16 incluido).
- `armeabi-v7a` → dispositivos antiguos de 32 bits.
- `--combined` → un único APK con todas las ABIs (para compartir).

## Desarrollo

- **Probar el juego localmente** (si tienes el SDK de Ren'Py en el host):
  `renpy.sh .` — o dentro de Docker: `./build.sh --target desktop --shell`.
- **Lint y smoke test**: `./build.sh --target desktop --lint --test`.
  El smoke test corre el juego completo (menú → diálogo → elección → pantallas)
  de forma headless dentro del contenedor.
- **Versión web**: `python3 -m pytest tools/webexport/tests` comprueba el
  conversor (parser, Python→JS y el recorrido headless del guion real);
  `python3 tools/build_web.py --smoke` añade el smoke test en Chromium.
- **Versión**: fuente de verdad `game/options.rpy` (`config.version`);
  `android.json` se sincroniza automáticamente en cada build Android.

### Compatibilidad de partidas guardadas

Los `.rpyc` se regeneran en cada build. Para releases que deban conservar
partidas guardadas, copia los `.rpyc` de la versión publicada a `old-game/`
(misma estructura que `game/`); Ren'Py los usará para conservar los IDs.
(Están en `.gitignore`; gestiona `old-game/` según tu flujo de releases.)

## Rollback de versión del motor

Si una versión nueva del SDK diera problemas:

```bash
./build.sh --target android --renpy-version 8.5.3 --rebuild-image
```

## Notas

- Requisitos Android de Ren'Py 8.6: Android 5.0+ con OpenGL ES 3.0
  (minSdk 23 / targetSdk 36 en el APK).
- Ren'Py y RAPT contienen software bajo LGPL; incluye la mención de licencias
  en la pantalla "Acerca de" del juego (ya está en `screens.rpy`).
- La orientación Android se cambia en `android.json` (`orientation`:
  `sensorLandscape`, `portrait`, `sensorPortrait`…).
