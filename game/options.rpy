################################################################################
## options.rpy — Configuración del juego y del proceso de compilación.

## Nombre del juego, mostrado en el menú principal y en la barra de título.
define config.name = _("Ceniza y Corona")

## Mostrar el nombre sobre el menú principal.
define gui.show_name = True

## Versión del juego.
define config.version = "0.0.3-pre"

## Nombre usado para los directorios y ejecutables de las distribuciones.
## Sin espacios, dos puntos ni punto y coma.
define build.name = "VisualNovelAI"

## Directorio único para las partidas guardadas.
define config.save_directory = "VisualNovelAI-1765320000"

## Modo desarrollador: activo desde el SDK, desactivado en las builds.
define config.developer = "auto"
define config.check_conflicting_properties = True

## Tamaño de las miniaturas de guardado (se muestran en Cargar/Guardar).
define config.thumbnail_width = 364
define config.thumbnail_height = 170

## Carga diferida de las traducciones (game/tl/<idioma>/): acelera el arranque
## de juegos grandes. Los archivos de tl sólo contienen bloques `translate`.
define config.defer_tl_scripts = True

## Transiciones por defecto.
define config.enter_transition = dissolve
define config.exit_transition = dissolve
define config.intra_transition = dissolve
define config.after_load_transition = None
define config.end_game_transition = fade

## Historial de diálogos: entradas conservadas en `_history_list` (y, vía
## scripts/historial.rpy, en persistent.vn_history_log). Sin esta definición
## Ren'Py no registra el historial y la pantalla Historial siempre está vacía.
define config.history_length = 250

## La línea que se está mostrando aparece ya en el historial.
define config.history_current_dialogue = True

## Profundidad del rebobinado, alineada con el historial para que los saltos
## "Ir a esta línea" alcancen las 250 entradas visibles.
define config.rollback_length = 250
define config.hard_rollback_limit = 250

################################################################################
## Compilación.

init python:

    ## Sólo 64 bits: excluye las librerías x86 de 32 bits.
    build.include_i686 = False

    ## No incluir los archivos de pruebas en las distribuciones.
    build.classify("game/test_*.rpy", None)

    ## No empaquetar artefactos de builds anteriores, secretos, guion fuente ni toolchain.
    build.classify("build-output/**", None)
    build.classify("android.keystore", None)
    build.classify("bundle.keystore", None)
    build.classify("docker/**", None)
    build.classify("guion/**", None)
    build.classify("tools/**", None)
    build.classify("build.sh", None)
    build.classify("README.md", None)
    build.classify(".env", None)
    build.classify(".env.*", None)
    build.classify(".gitignore", None)
    build.classify("nohup.out", None)
    build.classify("pids.txt", None)
    build.classify("log.txt", None)
    build.classify("errors.txt", None)
    build.classify("traceback.txt", None)
