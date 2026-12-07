#!/usr/bin/env bash
#
# build.sh — Compilación multiplataforma de Visual Novel AI (Ren'Py) vía Docker.
#
#   ./build.sh --target android|windows|linux|desktop|all [opciones]
#   ./build.sh --help
#
# El proyecto (game/, android.json, etc.) vive en este repositorio; el motor
# Ren'Py y todo el toolchain (JDK 21 + Android SDK) viven en las imágenes
# Docker definidas en docker/Dockerfile.
#
# Antes de compilar, los assets de guion/ se comprimen dentro de la imagen
# Docker 'renpy-assets' y se copian a game/ (imágenes JPG/PNG y BGM en OGG);
# esos archivos generados NO se suben a git. Con --release se crea el tag y la
# GitHub Release con los artefactos y el detalle de commits (todo en local,
# nunca en CI/CD).

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# -----------------------------------------------------------------------------
# Configuración base (sobreescribible por entorno o flags)
# -----------------------------------------------------------------------------
RENPY_VERSION="${RENPY_VERSION:-8.6.0}"
ANDROID_PLATFORM="${ANDROID_PLATFORM:-android-36}"
CMDLINE_TOOLS_VERSION="${CMDLINE_TOOLS_VERSION:-11076708}"
IMAGE_PREFIX="${IMAGE_PREFIX:-vnai-renpy}"

## Parámetros "tuneables" de la compresión de assets (ver tools/prepare_assets.py).
IMG_SIZE="${IMG_SIZE:-720}"             # altura 720p (1280x720 escenas, 720x720 FG)
JPG_QUALITY="${JPG_QUALITY:-85}"        # calidad JPEG de las escenas y menú (1-100)
PNG_QUALITY="${PNG_QUALITY:-70-85}"     # rango de calidad pngquant de los FG
OPUS_BITRATE="${OPUS_BITRATE:-96k}"     # bitrate Opus de la música BGM y audio de video
VIDEO_CRF="${VIDEO_CRF:-32}"            # calidad VP9 CRF de los videos WebM
ASSETS_JOBS="${ASSETS_JOBS:-}"           # procesos en paralelo ("" = nº de CPU)

RENPY_SDK="/opt/renpy-sdk"
DEFAULT_ABIS=("arm64-v8a" "armeabi-v7a")
KNOWN_ABIS="arm64-v8a armeabi-v7a x86_64 x86 armeabi"

# -----------------------------------------------------------------------------
# Opciones
# -----------------------------------------------------------------------------
TARGET=""
OUTPUT_DIR="build-output"
ABIS_INPUT=""
COMBINED=0
AAB=0
PKG_NAME=""
VERSION=""
DO_LINT=0
DO_TEST=0
DO_CLEAN=0
DO_INSTALL=0
REBUILD_IMAGE=0
DO_SHELL=0
NO_CACHE=""
DO_ASSETS=1
CLEAN_ASSETS=0
ASSETS_ONLY=0
DO_RELEASE=0
RELEASE_TAG=""
NOTES_FILE=""
RES_TAG="${RES_TAG:-}"

# -----------------------------------------------------------------------------
# Ayuda
# -----------------------------------------------------------------------------
usage() {
  cat <<'EOF'
build.sh — compilación multiplataforma de Visual Novel AI (Ren'Py) vía Docker.

USO
  ./build.sh --target <objetivo> [opciones]
  ./build.sh --help

OBJETIVOS (--target)
  android    APK(s) Android vía RAPT. Por defecto genera DOS APKs:
             arm64-v8a (dispositivos modernos, p. ej. Redmi 14C) y
             armeabi-v7a (32 bits, dispositivos antiguos).
  windows    ZIP para Windows x86_64.
  linux      TAR.BZ2 para Linux x86_64.
  desktop    ZIP "pc" combinado: Windows x64 + Linux x64 en un único ZIP.
  web        Versión web (sitio estático + ZIP) con un motor HTML/JS propio:
             convierte el guion y los assets (WebP/Opus/WOFF2) y deja el sitio
             en <salida>/web/cenizaycorona/ listo para GitHub Pages u otro
             hosting estático (rutas relativas: sirve bajo cualquier subruta).
             Respeta IMG_SIZE (720/1080), JPG_QUALITY, OPUS_BITRATE y --res-tag.
  all        desktop + android + web.

OPCIONES ANDROID
  --abis "lista"     ABIs a compilar, separadas por espacios:
                       arm64-v8a    Android moderno 64 bits (Redmi 14C y similares)
                       armeabi-v7a  Android antiguo 32 bits (6.0+)
                       x86_64       Emuladores
                     Default: "arm64-v8a armeabi-v7a" → un APK por ABI.
  --combined         Un solo APK con las ABIs de --abis; si no se pasó --abis,
                     con TODAS las ABIs disponibles (universal).
  --aab              Produce .aab (Google Play) en lugar de .apk.
  --package-name ID  Cambia el applicationId en android.json
                     (p. ej. com.tuestudio.tujuego).
  --install          Instala el primer APK generado con adb del host
                     (requiere adb y dispositivo conectado).

OPCIONES GENERALES
  --version X.Y      Fija la versión en game/options.rpy y android.json.
  --lint             Lint de Ren'Py antes de compilar (falla si hay errores).
  --test             Smoke test headless (testsuite "smoke") antes de compilar.
  --clean            Borra el directorio de salida antes de compilar.
  --output DIR       Directorio de salida (default: build-output).
  --renpy-version V  Versión del SDK de Ren'Py para la imagen (default 8.6.0).
  --rebuild-image    Fuerza la reconstrucción de las imágenes Docker.
  --no-cache         Pasa --no-cache al docker build.
  --shell            Abre una shell bash dentro de la imagen (debug).
  -h, --help         Esta ayuda.

PREPARACIÓN DE ASSETS (automática antes de compilar)
  Comprime guion/render/renders/, guion/bgm/ y guion/videos/ dentro de la imagen
  Docker 'renpy-assets' y los copia a game/ para la compilación:
    escenas  -> game/images/renders/<conjunto>/<id>/<id>.jpg   (JPG 720p, 85%)
    sprites  -> game/images/renders/<conjunto>/fg/<pj>/<pj>.png (PNG + alfa)
    menú     -> game/images/gui/main_menu_bg.jpg               (JPG 1280x720, 85%)
    música   -> game/audio/bgm/<nombre>.opus                   (Opus)
    videos   -> game/videos/<nombre>.webm                      (VP9 + Opus 720p)
  Estos archivos generados NO se suben a git: se regeneran en cada build.
  Conjuntos preparados (orden por defecto y respaldo):
    nanobanana (por defecto) -> minimax -> qwen-v1 -> qwen-v2 -> qwen-v3

  --assets-only      Sólo prepara los assets (no compila; no requiere --target).
  --clean-assets     Regenera todos los assets aunque estén al día.
  --skip-assets      No toca los assets (usa los ya generados en game/).

RELEASE (tag + GitHub Release, todo en local con `gh`)
  --release [TAG]    Tras compilar: crea el tag anotado (default: v<config.version>),
                     lo sube, redacta las notas de release con el detalle de
                     commits asociados y publica una GitHub Release (pre-release
                     si el tag contiene pre/alpha/beta/rc) con los artefactos.
                     Si la release ya existe en GitHub, se actualizan sus
                     artefactos y notas (el tag se reubica en HEAD).
  --notes FILE       Markdown con el resumen de novedades que se incrusta en las
                     notas (opcional; se redacta un texto por defecto si falta).

VARIABLES DE ENTORNO
  RENPY_VERSION          (8.6.0)   Versión del SDK.
  ANDROID_PLATFORM       (android-36) Plataforma Android instalada en la imagen.
  CMDLINE_TOOLS_VERSION  (11076708) Versión de Android command-line tools.
  IMAGE_PREFIX           (vnai-renpy) Prefijo de los tags de imagen.

PARÁMETROS TUNEABLES DE COMPRESIÓN (env, o flags de tools/prepare_assets.py)
  IMG_SIZE           (720)     Altura 720p (1280x720 escenas, 720x720 sprites FG).
  JPG_QUALITY        (85)      Calidad JPEG de las escenas y menú (1-100).
  PNG_QUALITY        (70-85)   Rango de calidad pngquant de los sprites FG.
  OPUS_BITRATE       (96k)     Bitrate Opus de la música BGM y audio de video.
  VIDEO_CRF          (32)      Calidad VP9 CRF de los videos WebM.
  ASSETS_JOBS        (nº CPU)  Procesos de compresión en paralelo.

SALIDAS
  build-output/android/VisualNovelAI-<ver>-<abi>.apk   (o .aab / -combined / -universal)
  build-output/windows/VisualNovelAI-<ver>-win.zip
  build-output/linux/VisualNovelAI-<ver>-linux.tar.bz2
  build-output/desktop/VisualNovelAI-<ver>-pc.zip
  build-output/web/cenizaycorona/                     (sitio estático, --target web)
  build-output/web/VisualNovelAI-<ver>[-<res-tag>]-web.zip
  build-output/release-notes-<tag>.md                  (con --release)

PRIMER USO
  Las imágenes Docker se construyen automáticamente en la primera compilación
  (descarga ~2.5 GB). La firma Android usa android.keystore + bundle.keystore
  en la raíz del repositorio; se generan automáticamente la primera vez
  (alias "android", contraseña "android") y no se suben al repositorio.
  Si piensas publicar actualizaciones, haz copia segura de android.keystore.
  --release necesita GitHub CLI (`gh`) autenticada (gh auth login).

EJEMPLOS
  ./build.sh --target android                        # 2 APKs: arm64 + armv7
  ./build.sh --target android --abis "arm64-v8a"     # sólo Redmi 14C (arm64)
  ./build.sh --target android --combined             # un APK universal
  ./build.sh --target android --aab                  # bundle para Google Play
  ./build.sh --target all --lint --test              # todo, con validación
  ./build.sh --target windows
  ./build.sh --target web                            # versión web (sitio + zip)
  ./build.sh --target desktop --output dist
  ./build.sh --clean --target android --abis "arm64-v8a" --install
  ./build.sh --assets-only --clean-assets            # regenera game/images y ogg
  IMG_SIZE=1024 JPG_QUALITY=90 ./build.sh --assets-only   # assets más pesados
  ./build.sh --target all --release v0.0.2-pre --notes notas.md   # compila y publica
EOF
}

die() { echo "ERROR: $*" >&2; exit 1; }

log() { echo "==> $*"; }

# -----------------------------------------------------------------------------
# Parseo de argumentos
# -----------------------------------------------------------------------------
if [[ $# -eq 0 ]]; then
  usage
  exit 0
fi

while [[ $# -gt 0 ]]; do
  case "$1" in
    -t|--target)        TARGET="${2:?falta valor para --target}"; shift 2 ;;
    --target=*)         TARGET="${1#*=}"; shift ;;
    -o|--output)        OUTPUT_DIR="${2:?falta valor para --output}"; shift 2 ;;
    --abis)             ABIS_INPUT="${2:?falta valor para --abis}"; shift 2 ;;
    --combined)         COMBINED=1; shift ;;
    --aab)              AAB=1; shift ;;
    --package-name)     PKG_NAME="${2:?falta valor para --package-name}"; shift 2 ;;
    --version)          VERSION="${2:?falta valor para --version}"; shift 2 ;;
    --renpy-version)    RENPY_VERSION="${2:?falta valor para --renpy-version}"; shift 2 ;;
    --lint)             DO_LINT=1; shift ;;
    --test)             DO_TEST=1; shift ;;
    --clean)            DO_CLEAN=1; shift ;;
    --install)          DO_INSTALL=1; shift ;;
    --rebuild-image)    REBUILD_IMAGE=1; shift ;;
    --no-cache)         NO_CACHE="--no-cache"; shift ;;
    --shell)            DO_SHELL=1; shift ;;
    --assets-only)      ASSETS_ONLY=1; shift ;;
    --clean-assets)     CLEAN_ASSETS=1; shift ;;
    --skip-assets)      DO_ASSETS=0; shift ;;
    --release)          DO_RELEASE=1
                        if [[ $# -ge 2 && "$2" != -* ]]; then RELEASE_TAG="$2"; shift; fi
                        shift ;;
    --release=*)        DO_RELEASE=1; RELEASE_TAG="${1#*=}"; shift ;;
    --notes)            NOTES_FILE="${2:?falta valor para --notes}"; shift 2 ;;
    --notes=*)          NOTES_FILE="${1#*=}"; shift ;;
    --res-tag)          RES_TAG="${2:?falta valor para --res-tag}"; shift 2 ;;
    --res-tag=*)        RES_TAG="${1#*=}"; shift ;;
    -h|--help)          usage; exit 0 ;;
    *)                  usage >&2; die "opción desconocida: $1" ;;
  esac
done

IMG_DESKTOP="${IMAGE_PREFIX}-desktop:${RENPY_VERSION}"
IMG_ANDROID="${IMAGE_PREFIX}-android:${RENPY_VERSION}"
IMG_ASSETS="${IMAGE_PREFIX}-assets:${RENPY_VERSION}"

# -----------------------------------------------------------------------------
# Helpers Docker
# -----------------------------------------------------------------------------
need_docker() {
  command -v docker >/dev/null 2>&1 || die "Docker no está instalado o no está en PATH."
  docker info >/dev/null 2>&1 || die "Docker no responde (¿el daemon está levantado? ¿tu usuario está en el grupo docker?)."
}

ensure_image() {
  local image="$1" stage="$2"
  if [[ $REBUILD_IMAGE -eq 1 ]] || ! docker image inspect "$image" >/dev/null 2>&1; then
    log "Construyendo imagen $image (puede tardar la primera vez)…"
    docker build $NO_CACHE \
      -f docker/Dockerfile \
      --target "$stage" \
      --build-arg RENPY_VERSION="$RENPY_VERSION" \
      --build-arg ANDROID_PLATFORM="$ANDROID_PLATFORM" \
      --build-arg CMDLINE_TOOLS_VERSION="$CMDLINE_TOOLS_VERSION" \
      -t "$image" .
  fi
}

# docker_run <imagen> <env "K=V K2=V2"> <comando>
docker_run() {
  local image="$1" envstr="$2" cmd="$3"
  local eargs=()
  local kv
  if [[ -n "$envstr" ]]; then
    for kv in $envstr; do eargs+=(--env "$kv"); done
  fi
  docker run --rm --init \
    --user "$(id -u):$(id -g)" \
    --env HOME=/tmp \
    --env RAPT_NO_TERMS=1 \
    "${eargs[@]}" \
    --volume "$SCRIPT_DIR":/work \
    --workdir /work \
    "$image" bash -ec "$cmd"
}

# -----------------------------------------------------------------------------
# Helpers del proyecto
# -----------------------------------------------------------------------------
game_version() { sed -nE 's/^[[:space:]]*define config\.version = "([^"]+)".*/\1/p' game/options.rpy | head -1; }
game_buildname() { sed -nE 's/^[[:space:]]*define build\.name = "([^"]+)".*/\1/p' game/options.rpy | head -1; }

run_lint() {
  log "Lint de Ren'Py…"
  docker_run "$IMG_DESKTOP" "" "$RENPY_SDK/renpy.sh /work lint --error-code"
  log "Lint OK."
}

run_test() {
  log "Smoke test headless (testsuite 'smoke', bajo xvfb)…"
  docker_run "$IMG_DESKTOP" "" "xvfb-run -a $RENPY_SDK/renpy.sh /work test smoke"
  log "Smoke test OK."
}

# -----------------------------------------------------------------------------
# Assets: compresión de renders y BGM a game/ (generados; NO se suben a git)
# -----------------------------------------------------------------------------
prepare_assets() {
  local clean_flag=""
  [[ $CLEAN_ASSETS -eq 1 ]] && clean_flag="--clean"
  [[ -n "$ASSETS_JOBS" ]] && export ASSETS_JOBS
  log "Comprimiendo assets a game/ (IMG_SIZE=${IMG_SIZE}p, JPG_QUALITY=$JPG_QUALITY, PNG_QUALITY=$PNG_QUALITY, OPUS_BITRATE=$OPUS_BITRATE, VIDEO_CRF=$VIDEO_CRF)…"
  ensure_image "$IMG_ASSETS" renpy-assets
  docker_run "$IMG_ASSETS" \
    "IMG_SIZE=$IMG_SIZE JPG_QUALITY=$JPG_QUALITY PNG_QUALITY=$PNG_QUALITY OPUS_BITRATE=$OPUS_BITRATE VIDEO_CRF=$VIDEO_CRF ASSETS_JOBS=$ASSETS_JOBS" \
    "python3 /work/tools/prepare_assets.py --root /work $clean_flag"
}

# -----------------------------------------------------------------------------
# Release: tag anotado + GitHub Release con artefactos y notas (vía gh, en local)
# -----------------------------------------------------------------------------
run_release() {
  local tag="$RELEASE_TAG"
  [[ -z "$tag" ]] && tag="v$(game_version)"
  case "$tag" in v*) ;; *) tag="v$tag" ;; esac

  command -v gh >/dev/null 2>&1 || die "--release necesita GitHub CLI (gh) en el PATH del host."
  gh auth status >/dev/null 2>&1 || die "gh no está autenticado (ejecuta 'gh auth login')."

  ## Si la release ya existe en GitHub se ACTUALIZAN sus artefactos y notas
  ## (útil tras corregir bugs sin crear otra versión); si no, se crea.
  local update=0
  if gh release view "$tag" >/dev/null 2>&1; then
    update=1
  else
    git rev-parse -q --verify "refs/tags/$tag" >/dev/null 2>&1 && die "el tag $tag ya existe."
  fi

  local -a artifacts=()
  mapfile -t artifacts < <(find "$OUTPUT_DIR" -type f \
    \( -name '*.apk' -o -name '*.aab' -o -name '*.zip' -o -name '*.tar.bz2' \) | sort)
  [[ ${#artifacts[@]} -gt 0 ]] || die "no hay artefactos en $OUTPUT_DIR/ que publicar."

  if [[ -n "$NOTES_FILE" && ! -f "$NOTES_FILE" ]]; then
    die "no existe el archivo de notas: $NOTES_FILE"
  fi
  if [[ -n "$(git status --porcelain)" ]]; then
    log "AVISO: hay cambios sin commitear; el tag apuntará al último commit hecho."
  fi

  ## Detalle de commits asociados: desde el tag anterior (si lo hay) hasta HEAD.
  ## --exclude "$tag": en modo actualización el propio tag ya existe en el
  ## historial y no debe aparecer como "tag anterior".
  local prev range
  prev="$(git describe --tags --abbrev=0 --exclude "$tag" HEAD 2>/dev/null || true)"
  range="${prev:+$prev..}HEAD"

  local notes="$OUTPUT_DIR/release-notes-$tag.md"
  {
    echo "# Ceniza y Corona — $tag"
    echo
    case "$tag" in
      *pre*|*alpha*|*beta*|*rc*)
        echo "> ⚠️ **Pre-release**: versión de vista previa; puede contener errores."
        echo ;;
    esac
    echo "## Novedades"
    echo
    if [[ -n "$NOTES_FILE" ]]; then
      cat "$NOTES_FILE"
    else
      echo "Consulta la lista de commits asociados para el detalle de los cambios."
    fi
    echo
    echo "## Commits asociados${prev:+ ($prev → HEAD)}"
    echo
    git log --pretty='- `%h` %s (%an, %ad)' --date=short "$range"
    echo
    echo "## Artefactos"
    echo
    echo "| Archivo | Tamaño | SHA-256 |"
    echo "|---|---|---|"
    local f
    for f in "${artifacts[@]}"; do
      echo "| $(basename "$f") | $(du -h "$f" | cut -f1) | \`$(sha256sum "$f" | cut -d' ' -f1)\` |"
    done
  } > "$notes"
  log "Notas de release redactadas en $notes"

  if [[ $update -eq 1 ]]; then
    log "La release $tag ya existe: actualizando artefactos y notas…"
    git tag -fa "$tag" -m "Ceniza y Corona $tag" HEAD
    git push origin HEAD
    git push -f origin "refs/tags/$tag"
    gh release upload "$tag" --clobber "${artifacts[@]}"
    gh release edit "$tag" --notes-file "$notes"
  else
    log "Creando tag anotado $tag…"
    git tag -a "$tag" -m "Ceniza y Corona $tag"
    git push origin HEAD
    git push origin "refs/tags/$tag"

    local -a prerelease=()
    case "$tag" in
      *pre*|*alpha*|*beta*|*rc*) prerelease=(--prerelease) ;;
    esac
    log "Publicando GitHub Release $tag con ${#artifacts[@]} artefactos…"
    gh release create "$tag" "${prerelease[@]}" \
      --title "Ceniza y Corona $tag" \
      --notes-file "$notes" \
      "${artifacts[@]}"
  fi
  log "Release publicada: $(gh release view "$tag" --json url -q .url 2>/dev/null || echo "$tag")"
}

# -----------------------------------------------------------------------------
# Desktop: Windows x64 / Linux x64
# -----------------------------------------------------------------------------
build_desktop_package() {
  local pkg="$1" subdir="$2"
  mkdir -p "$OUTPUT_DIR/$subdir"
  log "Compilando paquete '$pkg' → $OUTPUT_DIR/$subdir/"
  docker_run "$IMG_DESKTOP" "" \
    "$RENPY_SDK/renpy.sh $RENPY_SDK/launcher distribute /work --package $pkg --destination /work/$OUTPUT_DIR/$subdir"
  if [[ -n "$RES_TAG" ]]; then
    local v b f ext
    v="$(game_version)"
    b="$(game_buildname)"
    for f in "$OUTPUT_DIR/$subdir/${b}-${v}-${pkg}".*; do
      [[ -e "$f" ]] || continue
      ext="${f#"$OUTPUT_DIR/$subdir/${b}-${v}-${pkg}"}"
      mv "$f" "$OUTPUT_DIR/$subdir/${b}-${v}-${RES_TAG}-${pkg}${ext}"
    done
  fi
}

# -----------------------------------------------------------------------------
# Web: sitio estático + zip (guion convertido y assets WebP/Opus/WOFF2)
# -----------------------------------------------------------------------------
target_web() {
  ensure_image "$IMG_ASSETS" renpy-assets
  log "Generando la versión web (motor HTML/JS, WebP ${IMG_SIZE}p q${JPG_QUALITY}, Opus ${OPUS_BITRATE})…"
  local extra=""
  [[ -n "$RES_TAG" ]] && extra="--res-tag '$RES_TAG'"
  docker_run "$IMG_ASSETS" \
    "IMG_SIZE=$IMG_SIZE JPG_QUALITY=$JPG_QUALITY OPUS_BITRATE=$OPUS_BITRATE ASSETS_JOBS=$ASSETS_JOBS" \
    "python3 /work/tools/build_web.py --root /work --output /work/$OUTPUT_DIR/web $extra"
  log "Sitio web: $OUTPUT_DIR/web/cenizaycorona/ (contenido listo para publicar)."
}

# -----------------------------------------------------------------------------
# Android
# -----------------------------------------------------------------------------
ensure_android_keys() {
  if [[ ! -f android.keystore || ! -f bundle.keystore ]]; then
    log "Generando keystores locales (android.keystore / bundle.keystore)…"
    docker_run "$IMG_ANDROID" "" '
      if [ ! -f /work/android.keystore ]; then
        keytool -genkey -keystore /work/android.keystore -alias android \
          -keyalg RSA -keysize 2048 -keypass android -storepass android \
          -dname "CN=Visual Novel AI Creator" -validity 20000
      fi
      if [ ! -f /work/bundle.keystore ]; then
        cp /work/android.keystore /work/bundle.keystore
      fi
    '
    log "IMPORTANTE: haz copia segura de android.keystore (necesario para actualizar la app)."
  fi
}

update_android_json() {
  if [[ -n "$VERSION" ]]; then
    sed -i "s/^define config\.version = \"[^\"]*\"/define config.version = \"$VERSION\"/" game/options.rpy
  fi
  if [[ -n "$PKG_NAME" ]]; then
    sed -i "s/\"package\": \"[^\"]*\"/\"package\": \"$PKG_NAME\"/" android.json
  fi
  local v
  v="$(game_version)"
  [[ -z "$v" ]] && die "No pude leer config.version en game/options.rpy"
  sed -i "s/\"version\": \"[^\"]*\"/\"version\": \"$v\"/" android.json
  local pkg
  pkg="$(sed -nE 's/.*"package": "([^"]+)".*/\1/p' android.json | head -1)"
  log "android.json → package=$pkg  versión=$v"
}

# Compila un APK/AAB con las ABIs indicadas ("" = sin filtrar: todas).
run_android_build() {
  local wanted="$1"
  local filter=""
  local flags=""
  [[ $AAB -eq 1 ]] && flags="--bundle"
  if [[ -n "$wanted" ]]; then
    filter="JNILIBS=$RENPY_SDK/rapt/prototype/renpyandroid/src/main/jniLibs; cd \"\$JNILIBS\"; for d in */; do d=\${d%/}; case \" $wanted \" in *\" \$d \"*) ;; *) rm -rf \"\$d\" ;; esac; done; cd /work"
  fi
  docker_run "$IMG_ANDROID" "WANTED_ABIS=$wanted SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy" "
    ${filter}
    $RENPY_SDK/renpy.sh $RENPY_SDK/launcher android_build /work --destination /work/$OUTPUT_DIR/android $flags
  "
}

rename_android_output() {
  local suffix="$1"
  local tag_part="${RES_TAG:+${RES_TAG}-}${suffix}"
  local v b f found=0
  v="$(game_version)"
  b="$(game_buildname)"
  for f in "$OUTPUT_DIR/android"/*-release.apk; do
    [[ -e "$f" ]] || continue
    mv "$f" "$OUTPUT_DIR/android/${b}-${v}-${tag_part}.apk"
    found=1
  done
  for f in "$OUTPUT_DIR/android"/*-release.aab; do
    [[ -e "$f" ]] || continue
    mv "$f" "$OUTPUT_DIR/android/${b}-${v}-${tag_part}.aab"
    found=1
  done
  [[ $found -eq 1 ]] || die "La compilación Android no produjo ningún artefacto."
}

target_android() {
  ensure_image "$IMG_ANDROID" renpy-android
  ensure_android_keys
  update_android_json
  mkdir -p "$OUTPUT_DIR/android"

  local -a abis=()
  local abi
  if [[ -n "$ABIS_INPUT" ]]; then
    for abi in $ABIS_INPUT; do
      case " $KNOWN_ABIS " in
        *" $abi "*) abis+=("$abi") ;;
        *) die "ABI desconocida: '$abi' (válidas: $KNOWN_ABIS)" ;;
      esac
    done
  else
    abis=("${DEFAULT_ABIS[@]}")
  fi

  if [[ $COMBINED -eq 1 ]]; then
    if [[ ${#abis[@]} -eq 0 ]]; then
      log "Compilando APK universal (todas las ABIs)…"
      run_android_build ""
      rename_android_output "universal"
    else
      log "Compilando APK combinado (${abis[*]})…"
      run_android_build "${abis[*]}"
      rename_android_output "combined"
    fi
  else
    for abi in "${abis[@]}"; do
      log "Compilando APK $abi…"
      run_android_build "$abi"
      rename_android_output "$abi"
    done
  fi

  if [[ $DO_INSTALL -eq 1 ]]; then
    command -v adb >/dev/null 2>&1 || die "adb no está en PATH del host (instala Android platform-tools)."
    local apk
    apk="$(ls -t "$OUTPUT_DIR/android"/*.apk 2>/dev/null | head -1 || true)"
    [[ -n "$apk" ]] || die "No hay APK para instalar."
    log "Instalando $(basename "$apk") vía adb…"
    adb install -r "$apk"
  fi
}

# -----------------------------------------------------------------------------
# Flujo principal
# -----------------------------------------------------------------------------
need_docker

if [[ $DO_CLEAN -eq 1 ]]; then
  log "Limpiando $OUTPUT_DIR/…"
  rm -rf "$OUTPUT_DIR"
fi

if [[ $ASSETS_ONLY -eq 1 && $DO_ASSETS -eq 0 ]]; then
  die "--assets-only y --skip-assets se excluyen mutuamente"
fi

if [[ -z "$TARGET" ]]; then
  if [[ $DO_CLEAN -eq 1 || $DO_SHELL -eq 1 || $ASSETS_ONLY -eq 1 || $DO_RELEASE -eq 1 ]]; then
    :  # --clean/--shell/--assets-only/--release pueden usarse sin target
  else
    usage >&2
    die "falta --target (o usa --help)"
  fi
fi

case "$TARGET" in
  android) IMAGE="$IMG_ANDROID" ; STAGE="renpy-android" ;;
  windows|linux|desktop) IMAGE="$IMG_DESKTOP" ; STAGE="renpy-desktop" ;;
  web) IMAGE="$IMG_ASSETS" ; STAGE="renpy-assets" ;;
  all) IMAGE="$IMG_ANDROID" ; STAGE="renpy-android" ;;
  "") IMAGE="$IMG_DESKTOP" ; STAGE="renpy-desktop" ;;
  *) usage >&2 ; die "target inválido: '$TARGET' (usa android|windows|linux|desktop|web|all)" ;;
esac

if [[ $DO_SHELL -eq 1 ]]; then
  ensure_image "$IMAGE" "$STAGE"
  log "Shell interactiva en $IMAGE (proyecto montado en /work)…"
  docker run --rm -it \
    --user "$(id -u):$(id -g)" \
    --env HOME=/tmp \
    --env RAPT_NO_TERMS=1 \
    --volume "$SCRIPT_DIR":/work \
    --workdir /work \
    "$IMAGE" bash
  exit 0
fi

## Compresión de renders y BGM a game/ (siempre que vaya a haber compilación).
if [[ $ASSETS_ONLY -eq 1 ]]; then
  prepare_assets
  exit 0
elif [[ $DO_ASSETS -eq 1 && ( -n "$TARGET" || $DO_LINT -eq 1 || $DO_TEST -eq 1 ) ]]; then
  prepare_assets
elif [[ $DO_ASSETS -eq 0 ]]; then
  log "Preparación de assets omitida (--skip-assets)."
fi

if [[ $DO_LINT -eq 1 ]]; then
  ensure_image "$IMG_DESKTOP" renpy-desktop
  run_lint
fi

if [[ $DO_TEST -eq 1 ]]; then
  ensure_image "$IMG_DESKTOP" renpy-desktop
  run_test
fi

case "$TARGET" in
  windows) ensure_image "$IMG_DESKTOP" renpy-desktop ; build_desktop_package win windows ;;
  linux)   ensure_image "$IMG_DESKTOP" renpy-desktop ; build_desktop_package linux linux ;;
  desktop) ensure_image "$IMG_DESKTOP" renpy-desktop ; build_desktop_package pc desktop ;;
  android) target_android ;;
  web) target_web ;;
  all)
    ensure_image "$IMG_DESKTOP" renpy-desktop
    build_desktop_package pc desktop
    target_android
    target_web
    ;;
esac

if [[ $DO_RELEASE -eq 1 ]]; then
  run_release
fi

echo
log "Artefactos generados:"
find "$OUTPUT_DIR" -type f \( -name '*.apk' -o -name '*.aab' -o -name '*.zip' -o -name '*.tar.bz2' \) -exec ls -lh {} \; 2>/dev/null || true
