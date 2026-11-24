################################################################################
## game/tl/japanese/style.rpy — Tipografía y saltos de línea para japonés.
##
## Se ejecuta al activar el idioma "japanese" (bloques `translate python` y
## `translate style`, permitidos en directorios tl/ con config.defer_tl_scripts).

translate japanese python:
    gui.text_font = "fonts/NotoSansJP-Regular.otf"
    gui.system_font = "fonts/NotoSansJP-Bold.otf"

translate japanese style default:
    font "fonts/NotoSansJP-Regular.otf"
    language "japanese-normal"
