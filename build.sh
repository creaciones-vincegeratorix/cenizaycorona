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
  all        desktop + android.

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

VARIABLES DE ENTORNO
  RENPY_VERSION          (8.6.0)   Versión del SDK.
  ANDROID_PLATFORM       (android-36) Plataforma Android instalada en la imagen.
  CMDLINE_TOOLS_VERSION  (11076708) Versión de Android command-line tools.
  IMAGE_PREFIX           (vnai-renpy) Prefijo de los tags de imagen.

SALIDAS
  build-output/android/VisualNovelAI-<ver>-<abi>.apk   (o .aab / -combined / -universal)
  build-output/windows/VisualNovelAI-<ver>-win.zip
  build-output/linux/VisualNovelAI-<ver>-linux.tar.bz2
  build-output/desktop/VisualNovelAI-<ver>-pc.zip

PRIMER USO
  Las imágenes Docker se construyen automáticamente en la primera compilación
  (descarga ~2.5 GB). La firma Android usa android.keystore + bundle.keystore
  en la raíz del repositorio; se generan automáticamente la primera vez
  (alias "android", contraseña "android") y no se suben al repositorio.
  Si piensas publicar actualizaciones, haz copia segura de android.keystore.

EJEMPLOS
  ./build.sh --target android                        # 2 APKs: arm64 + armv7
  ./build.sh --target android --abis "arm64-v8a"     # sólo Redmi 14C (arm64)
  ./build.sh --target android --combined             # un APK universal
  ./build.sh --target android --aab                  # bundle para Google Play
  ./build.sh --target all --lint --test              # todo, con validación
  ./build.sh --target windows
  ./build.sh --target desktop --output dist
  ./build.sh --clean --target android --abis "arm64-v8a" --install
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
    -h|--help)          usage; exit 0 ;;
    *)                  usage >&2; die "opción desconocida: $1" ;;
  esac
done

IMG_DESKTOP="${IMAGE_PREFIX}-desktop:${RENPY_VERSION}"
IMG_ANDROID="${IMAGE_PREFIX}-android:${RENPY_VERSION}"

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
# Desktop: Windows x64 / Linux x64
# -----------------------------------------------------------------------------
build_desktop_package() {
  local pkg="$1" subdir="$2"
  mkdir -p "$OUTPUT_DIR/$subdir"
  log "Compilando paquete '$pkg' → $OUTPUT_DIR/$subdir/"
  docker_run "$IMG_DESKTOP" "" \
    "$RENPY_SDK/renpy.sh $RENPY_SDK/launcher distribute /work --package $pkg --destination /work/$OUTPUT_DIR/$subdir"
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
  local v b f found=0
  v="$(game_version)"
  b="$(game_buildname)"
  for f in "$OUTPUT_DIR/android"/*-release.apk; do
    [[ -e "$f" ]] || continue
    mv "$f" "$OUTPUT_DIR/android/${b}-${v}-${suffix}.apk"
    found=1
  done
  for f in "$OUTPUT_DIR/android"/*-release.aab; do
    [[ -e "$f" ]] || continue
    mv "$f" "$OUTPUT_DIR/android/${b}-${v}-${suffix}.aab"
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

if [[ -z "$TARGET" ]]; then
  if [[ $DO_CLEAN -eq 1 || $DO_SHELL -eq 1 ]]; then
    :  # --clean/--shell pueden usarse sin target
  else
    usage >&2
    die "falta --target (o usa --help)"
  fi
fi

case "$TARGET" in
  android) IMAGE="$IMG_ANDROID" ; STAGE="renpy-android" ;;
  windows|linux|desktop) IMAGE="$IMG_DESKTOP" ; STAGE="renpy-desktop" ;;
  all) IMAGE="$IMG_ANDROID" ; STAGE="renpy-android" ;;
  "") IMAGE="$IMG_DESKTOP" ; STAGE="renpy-desktop" ;;
  *) usage >&2 ; die "target inválido: '$TARGET' (usa android|windows|linux|desktop|all)" ;;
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
  all)
    ensure_image "$IMG_DESKTOP" renpy-desktop
    build_desktop_package pc desktop
    target_android
    ;;
esac

echo
log "Artefactos generados:"
find "$OUTPUT_DIR" -type f \( -name '*.apk' -o -name '*.aab' -o -name '*.zip' -o -name '*.tar.bz2' \) -exec ls -lh {} \; 2>/dev/null || true
