# syntax=docker/dockerfile:1
################################################################################
## Toolchain de compilación para Visual Novel AI.
##
## Tres imágenes (stages), construidas por build.sh:
##   - renpy-desktop : Debian + Ren'Py SDK + RAPT  (Windows / Linux x64)
##   - renpy-android : renpy-desktop + JDK 21 + Android SDK  (APK / AAB)
##   - renpy-assets  : renpy-desktop + ffmpeg/imagemagick/pngquant/optipng
##                     (compresión de renders y BGM a game/, ver tools/prepare_assets.py;
##                      también pillow/fonttools/brotli para la versión web de build_web.py)
##
## Argumentos sobreescribibles:
##   docker build --build-arg RENPY_VERSION=8.5.3 ...
##   docker build --build-arg ANDROID_PLATFORM=android-35 ...
##   docker build --build-arg CMDLINE_TOOLS_VERSION=11076708 ...

ARG RENPY_VERSION=8.6.0

################################################################################
## Stage 1: Ren'Py SDK + RAPT (compilación desktop: Windows x64 / Linux x64).

FROM debian:bookworm-slim AS renpy-desktop

ARG RENPY_VERSION

RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
        ca-certificates \
        curl \
        bzip2 \
        xz-utils \
        unzip \
        zip \
        python3 \
        xvfb \
        xauth \
        libgl1 \
        libgl1-mesa-dri \
        libegl1 \
    && rm -rf /var/lib/apt/lists/*

## SDK de Ren'Py (incluye el launcher y el python embebido).
RUN curl -fsSL "https://www.renpy.org/dl/${RENPY_VERSION}/renpy-${RENPY_VERSION}-sdk.tar.bz2" -o /tmp/sdk.tbz \
    && tar -xjf /tmp/sdk.tbz -C /opt \
    && rm /tmp/sdk.tbz \
    && mv /opt/renpy-* /opt/renpy-sdk

## RAPT (Ren'Py Android Packaging Tool), necesario para android_build.
RUN curl -fsSL "https://www.renpy.org/dl/${RENPY_VERSION}/renpy-${RENPY_VERSION}-rapt.zip" -o /tmp/rapt.zip \
    && unzip -q /tmp/rapt.zip -d /tmp/rapt-x \
    && mv /tmp/rapt-x/rapt /opt/renpy-sdk/rapt \
    && rm -rf /tmp/rapt-x /tmp/rapt.zip

## Permisos para poder ejecutar como usuario no-root (build.sh usa --user).
RUN chmod -R a+rwX /opt/renpy-sdk \
    && mkdir -p /tmp/home && chmod 1777 /tmp

WORKDIR /opt/renpy-sdk

################################################################################
## Stage 2: toolchain Android (JDK 21 + SDK, sin NDK: RAPT 8.6 no lo necesita).

FROM renpy-desktop AS renpy-android

ARG ANDROID_PLATFORM=android-36
ARG CMDLINE_TOOLS_VERSION=11076708

ENV JAVA_HOME=/opt/jdk \
    ANDROID_HOME=/opt/android-sdk \
    ANDROID_SDK_ROOT=/opt/android-sdk \
    GRADLE_USER_HOME=/opt/gradle-home \
    PATH=/opt/jdk/bin:/opt/android-sdk/cmdline-tools/latest/bin:/opt/android-sdk/platform-tools:${PATH}

## Temurin JDK 21 (versión exacta que exige RAPT 8.6).
RUN curl -fsSL "https://api.adoptium.net/v3/binary/latest/21/ga/linux/x64/jdk/hotspot/normal/eclipse" -o /tmp/jdk.tgz \
    && mkdir -p /opt/jdk \
    && tar -xzf /tmp/jdk.tgz -C /opt/jdk --strip-components=1 \
    && rm /tmp/jdk.tgz

## Command-line tools del Android SDK.
RUN curl -fsSL "https://dl.google.com/android/repository/commandlinetools-linux-${CMDLINE_TOOLS_VERSION}_latest.zip" -o /tmp/ct.zip \
    && mkdir -p "${ANDROID_HOME}/cmdline-tools" \
    && unzip -q /tmp/ct.zip -d "${ANDROID_HOME}/cmdline-tools" \
    && mv "${ANDROID_HOME}/cmdline-tools/cmdline-tools" "${ANDROID_HOME}/cmdline-tools/latest" \
    && rm /tmp/ct.zip

## Paquetes exactos que instala RAPT 8.6 (platform-tools, android-36) más
## build-tools. Licencias aceptadas de antemano para builds sin interacción.
RUN yes | sdkmanager --licenses > /dev/null \
    && (sdkmanager "build-tools;36.0.0" || sdkmanager "build-tools;35.0.0") \
    && sdkmanager "platform-tools" "platforms;${ANDROID_PLATFORM}" \
    && chmod -R a+rwX /opt/android-sdk

## Warm-up de RAPT: sdk.txt le indica el SDK preinstalado (sin descargas),
## installsdk prepara el proyecto Gradle y gradlew pre-descarga la
## distribución de Gradle y los plugins (AGP), de modo que los builds
## posteriores funcionen incluso sin red.
##
## Nota: RAPT se importa con el Python empaquetado en el SDK (iconmaker
## necesita renpy.pygame) y desde la raíz del SDK: ese intérprete es
## aislado (ignora PYTHONPATH) y resuelve `renpy` desde el CWD. Las rutas
## de RAPT (plat.path) son absolutas, así que el CWD sólo importa para
## encontrar el paquete `renpy`.
## El estado del daemon y del proyecto creado por root se elimina tras el
## warm-up: los builds en tiempo de ejecución corren como el uid del host y
## no pueden hacer chmod sobre directorios ajenos. Los caches de
## dependencias de Gradle se conservan.
RUN echo "/opt/android-sdk" > /opt/renpy-sdk/rapt/sdk.txt \
    && cd /opt/renpy-sdk \
    && RAPT_NO_TERMS=1 /opt/renpy-sdk/lib/py3-linux-x86_64/python -c "import sys; sys.path[:0] = ['/opt/renpy-sdk', '/opt/renpy-sdk/rapt/buildlib']; import rapt.interface, rapt.install_sdk; rapt.install_sdk.install_sdk(rapt.interface.Interface())" \
    && echo "sdk.dir=/opt/android-sdk" > /opt/renpy-sdk/rapt/project/local.properties \
    && printf '%s\n' \
        'pluginManagement {' \
        '    repositories {' \
        '        google()' \
        '        mavenCentral()' \
        '        gradlePluginPortal()' \
        '    }' \
        '}' \
        'dependencyResolutionManagement {' \
        '    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)' \
        '    repositories {' \
        '        google()' \
        '        mavenCentral()' \
        '    }' \
        '}' \
        "include ':renpyiap', ':renpyandroid', ':app'" \
        > /opt/renpy-sdk/rapt/project/settings.gradle \
    && chmod +x /opt/renpy-sdk/rapt/project/gradlew \
    && /opt/renpy-sdk/rapt/project/gradlew -p /opt/renpy-sdk/rapt/project --no-daemon help > /dev/null \
    && rm -rf /opt/gradle-home/daemon /opt/renpy-sdk/rapt/project/.gradle \
    && chmod -R a+rwX /opt/renpy-sdk /opt/gradle-home

################################################################################
## Stage 3: herramientas de compresión de assets (imágenes y audio).
##
## OJO: se declara DESPUÉS de renpy-android a propósito. Cualquier capa nueva
## en renpy-desktop invalidaría la caché de renpy-android (JDK + Android SDK,
## ~2 GB de descarga); al ser un stage posterior, las dos etapas pesadas
## conservan su caché y sólo se construye esta capa pequeña.

FROM renpy-desktop AS renpy-assets

ENV U2NET_HOME=/opt/u2net

RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
        ffmpeg \
        imagemagick \
        pngquant \
        optipng \
        python3-pip \
    && rm -rf /var/lib/apt/lists/* \
    && pip3 install --no-cache-dir --break-system-packages "rembg[cpu]" pillow fonttools brotli \
    && mkdir -p /opt/u2net \
    && python3 -c "from rembg import new_session; new_session('isnet-general-use'); new_session('u2net')" \
    && chmod -R a+rX /opt/u2net
