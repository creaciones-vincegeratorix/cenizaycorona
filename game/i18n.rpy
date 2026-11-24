################################################################################
## i18n.rpy — Internacionalización: selector de idioma y primer arranque.
##
## - El español es el idioma fuente (idioma `None` de Ren'Py).
## - "english" y "japanese" viven en game/tl/<idioma>/ como traducciones.
## - La primera vez se muestra un selector antes del menú principal; después,
##   el idioma se cambia desde Preferencias.

## True cuando el jugador ya eligió idioma alguna vez (oculta el selector).
default persistent.vn_language_chosen = False


init python:

    def vn_select_language(lang):
        """Marca la elección de idioma y cambia el idioma del juego.

        `lang` es None para el idioma fuente (español), o el nombre de un
        idioma de game/tl/ ("english", "japanese").
        """
        persistent.vn_language_chosen = True
        renpy.change_language(lang)


################################################################################
## Pantalla de selección de idioma (primer arranque).
##
## Los rótulos de esta pantalla son siempre trilingües a propósito: se muestran
## ANTES de que exista un idioma activo, por lo que no se traducen (no llevan
## `_()` y no deben aparecer en los archivos de traducción).

screen language_select():

    modal True

    add "#0a0a0c"

    vbox:
        align (0.5, 0.5)
        spacing 42

        text "Elige tu idioma\nChoose your language\n言語を選択してください":
            xalign 0.5
            text_align 0.5
            size 44
            color "#ffffff"

        vbox:
            xalign 0.5
            spacing 18

            textbutton "Español":
                action [Function(vn_select_language, None), Return(True)]
                xsize 320
                text_xalign 0.5

            textbutton "English":
                action [Function(vn_select_language, "english"), Return(True)]
                xsize 320
                text_xalign 0.5

            textbutton "日本語":
                action [Function(vn_select_language, "japanese"), Return(True)]
                xsize 320
                text_xalign 0.5

        text "Puedes cambiarlo después en Preferencias\nYou can change it later in Preferences\nあとで「設定」から変更できます":
            xalign 0.5
            text_align 0.5
            size 22
            color "#b0b0ba"


################################################################################
## Arranque: se ejecuta antes del menú principal.

label splashscreen:

    if not persistent.vn_language_chosen:
        call screen language_select

    return
