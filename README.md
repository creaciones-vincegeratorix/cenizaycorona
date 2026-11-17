# Visual Novel AI

Novela visual hecha con [Ren'Py](https://www.renpy.org) 8.6. Este repositorio contiene
**sólo el proyecto** (guion, assets y configuración): el motor Ren'Py y todo el
toolchain de compilación (JDK, Android SDK) viven dentro de imágenes Docker, así
que en el host sólo necesitas Docker y `build.sh`.

## Requisitos

- Docker (daemon en ejecución y tu usuario en el grupo `docker`)
- `bash` y `sed` (estándar en Linux)
- Opcional: `adb` (Android platform-tools) para `--install`

## Primer uso

```bash
./build.sh --target android --abis "arm64-v8a"
```

La primera vez se construye la imagen Docker automáticamente (~2.5 GB de
descarga) y se generan las claves de firma locales (`android.keystore` y
`bundle.keystore`, no se suben al repositorio).

## build.sh

```
./build.sh --target android|windows|linux|desktop|all [opciones]
```

| Objetivo | Produce |
|---|---|
| `android` | APK(s) Android; por defecto uno por ABI: `arm64-v8a` + `armeabi-v7a` |
| `windows` | ZIP para Windows x86_64 |
| `linux` | TAR.BZ2 para Linux x86_64 |
| `desktop` | ZIP `pc` combinado (Windows x64 + Linux x64) |
| `all` | desktop + android |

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
| `--renpy-version 8.5.3` | Cambia la versión del SDK (reconstruye imagen) |
| `--rebuild-image` / `--no-cache` | Control de las imágenes Docker |
| `--shell` | Shell bash dentro de la imagen del target (debug) |

Las salidas quedan en `build-output/<target>/`.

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
docker/Dockerfile     ← imágenes: renpy-desktop y renpy-android
build.sh              ← CLI de compilación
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
