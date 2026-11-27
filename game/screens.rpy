################################################################################
## screens.rpy — Pantallas de Ceniza y Corona.
##
## Fondo oscuro con letras blancas, sin imágenes obligatorias. Incluye el
## selector de conjunto de imágenes (Qwen / MiniMax) en Preferencias.

################################################################################
## Diálogo.

screen say(who, what):

    style_prefix "say"

    window:

        id "window"

        vbox:
            spacing 12

            if who is not None:

                text who id "who" style "say_label"

            text what id "what" style "say_dialogue"


################################################################################
## Menú rápido, mostrado por defecto sobre la ventana de diálogo.

default quick_menu = True

define config.overlay_screens = ["quick_menu"]

screen quick_menu():

    zorder 100

    if quick_menu:

        hbox:
            style_prefix "quick"
            xalign 0.5
            yalign 1.0
            spacing 14

            textbutton _("Atrás") action Rollback()
            textbutton _("Historial") action ShowMenu("history")
            textbutton _("Omitir") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("Auto") action Preference("auto-forward", "toggle")
            textbutton _("Guardar") action ShowMenu("save")
            textbutton _("G.Cargar") action QuickLoad()
            textbutton _("G.Guardar") action QuickSave()
            textbutton _("Preferencias") action ShowMenu("preferences")
            textbutton _("Volver al inicio") action Confirm(
                _("¿Volver al inicio? Se perderá el progreso no guardado."),
                MainMenu(confirm=False))


################################################################################
## Elecciones.

screen choice(items):

    style_prefix "choice"

    ## Música de decisiones (bgm.rpy): silencio tenso mientras el menú está
    ## abierto y pista de la escena al cerrarlo.
    on "show" action Function(vn_bgm_on_choice)
    on "hide" action Function(vn_bgm_restore_scene)

    vbox:

        for i in items:

            textbutton i.caption action i.action


################################################################################
## Entrada de texto.

screen input(prompt):

    style_prefix "input"

    window:

        vbox:

            text prompt style "input_prompt"
            input id "input" style "input"


################################################################################
## Menú principal.

screen main_menu():

    on "show" action Function(vn_menu_reset_idle)

    add gui.main_menu_background
    add VnIdleTracker()

    timer 1.0 repeat True action Function(vn_menu_check_idle)

    text _(config.name):
        style "main_menu_title"

    text config.version:
        style "main_menu_version"

    vbox:
        style "main_menu_vbox"

        use navigation


################################################################################
## Navegación: usada por el menú principal y el menú de juego.

screen navigation():

    vbox:
        style_prefix "navigation"
        spacing 8

        if main_menu:

            textbutton _("Comenzar") action Start()

            textbutton _("Cargar") action ShowMenu("load")

            textbutton _("Galería") action ShowMenu("gallery")

            textbutton _("Música") action ShowMenu("music_room")

            textbutton _("Historial") action ShowMenu("history")

            textbutton _("Preferencias") action ShowMenu("preferences")

            textbutton _("Acerca de") action ShowMenu("about")

            textbutton _("Ayuda") action ShowMenu("help")

            if renpy.variant("large"):

                textbutton _("Salir") action Quit(confirm=not main_menu)

        else:

            textbutton _("Historial") action ShowMenu("history")

            textbutton _("Guardar") action ShowMenu("save")

            textbutton _("Cargar") action ShowMenu("load")

            textbutton _("Galería") action ShowMenu("gallery")

            textbutton _("Música") action ShowMenu("music_room")

            textbutton _("Preferencias") action ShowMenu("preferences")

            if _in_replay:

                textbutton _("Terminar repetición") action EndReplay(confirm=True)

            else:

                ## Volver al inicio (menú principal) disponible en todas las
                ## plataformas, con confirmación para no perder progreso.
                textbutton _("Volver al inicio") action Confirm(
                    _("¿Volver al inicio? Se perderá el progreso no guardado."),
                    MainMenu(confirm=False))

            if renpy.variant("medium"):

                textbutton _("Salir") action Quit(confirm=not main_menu)


################################################################################
## Menú de juego (pantallas de guardado, carga, preferencias, etc.).

screen game_menu(title, scroll=None, yinitial=0.0):

    add gui.game_menu_background

    text _(title):
        style "game_menu_title"

    hbox:
        style "game_menu_hbox"

        vbox:
            style "game_menu_nav_vbox"

            use navigation

        frame:
            style "game_menu_frame"

            if scroll == "viewport":

                viewport:
                    yinitial yinitial
                    scrollbars "vertical"
                    mousewheel True
                    draggable True
                    yfill True

                    vbox:
                        transclude

            else:

                transclude

    textbutton _("Volver"):
        style "return_button"
        xalign 0.98
        yalign 0.02
        text_style "return_button_text"
        action Return()

    if renpy.variant("large"):

        key "game_menu" action ShowMenu("save")


################################################################################
## Guardado / carga.

screen save():

    tag menu

    use file_slots(_("Guardar"))


screen load():

    tag menu

    use file_slots(_("Cargar"))


screen file_slots(title):

    default page_name_value = FilePageNameInputValue(pattern=_("Página {}"), auto=_("Automática"), quick=_("Rápidos"))

    use game_menu(title):

        fixed:
            yfill True

            hbox:
                style_prefix "page"
                xalign 0.5
                yalign 0.0
                spacing 10

                textbutton _("<") action FilePagePrevious()

                input value page_name_value style "page_name"

                textbutton _("Auto") action FilePage("auto")

                textbutton _("Rápidos") action FilePage("quick")

                textbutton _(">") action FilePageNext()

            grid gui.file_slot_cols gui.file_slot_rows:
                style_prefix "slot"
                xalign 0.5
                yalign 0.6
                spacing 12

                for i in range(gui.file_slot_cols * gui.file_slot_rows):

                    ## Cada ranura es un botón.
                    button:
                        action FileAction(i)

                        vbox:
                            spacing 4

                            add FileScreenshot(i) xalign 0.5

                            text FileTime(i, format=_("%A, %d de %B %Y, %H:%M")):
                                style "slot_time_text"

                            text FileSaveName(i):
                                style "slot_name_text"

                        key "save_delete" action FileDelete(i)


################################################################################
## Preferencias.

screen preferences():

    tag menu

    use game_menu(_("Preferencias"), scroll="viewport"):

        vbox:
            spacing 10

            ## Selector de idioma (i18n). Los nombres de idioma se muestran
            ## siempre en su propia lengua y no se traducen.
            vbox:
                style_prefix "radio"
                spacing 8

                label _("Idioma"):
                    style "pref_label"

                hbox:
                    spacing 14

                    textbutton "Español":
                        id "pref_lang_es"
                        action Function(vn_select_language, None)
                        selected (_preferences.language is None)

                    textbutton "English":
                        id "pref_lang_en"
                        action Function(vn_select_language, "english")
                        selected (_preferences.language == "english")

                    textbutton "日本語":
                        id "pref_lang_ja"
                        action Function(vn_select_language, "japanese")
                        selected (_preferences.language == "japanese")

            ## Personajes (sprites fg): por defecto no se muestran, sólo los
            ## fondos. Al activarlos aparecen en su escena actual.
            vbox:
                style_prefix "check"

                label _("Personajes"):
                    style "pref_label"

                textbutton _("Mostrar personajes") action [
                    ToggleField(persistent, "vn_show_fg", true_value=True, false_value=False),
                    Function(renpy.restart_interaction)]

            ## Selector del conjunto de imágenes renderizadas.
            ## Orden por defecto y respaldo: nanobanana -> minimax -> qwen v1, v2, v3.
            vbox:
                style_prefix "radio"
                spacing 8

                label _("Conjunto de imágenes"):
                    style "pref_label"

                hbox:
                    spacing 14
                    box_wrap True

                    textbutton _("Nano Banana"):
                        id "pref_nanobanana"
                        action SetField(persistent, "image_set", "nanobanana")

                    textbutton _("MiniMax"):
                        id "pref_minimax"
                        action SetField(persistent, "image_set", "minimax")

                    textbutton _("Qwen v1"):
                        id "pref_qwen_v1"
                        action SetField(persistent, "image_set", "qwen-v1")

                    textbutton _("Qwen v2"):
                        id "pref_qwen_v2"
                        action SetField(persistent, "image_set", "qwen-v2")

                    textbutton _("Qwen v3"):
                        id "pref_qwen_v3"
                        action SetField(persistent, "image_set", "qwen-v3")

                text vn_image_set_status() style "pref_note"

            vbox:
                style_prefix "radio"
                spacing 8

                label _("Pantalla"):
                    style "pref_label"

                hbox:
                    spacing 14
                    textbutton _("Ventana") action Preference("display", "window")
                    textbutton _("Pantalla completa") action Preference("display", "fullscreen")

            vbox:
                style_prefix "check"

                label _("Omitir"):
                    style "pref_label"

                textbutton _("Texto no visto") action Preference("skip", "toggle")
                textbutton _("Continuar tras las elecciones") action Preference("after choices", "toggle")
                textbutton _("Ignorar transiciones") action Preference("transitions", "toggle")

            hbox:
                style "pref_hbox"

                vbox:
                    label _("Velocidad del texto"):
                        style "pref_label"

                    bar value Preference("text speed") style "slider"

                vbox:
                    label _("Auto-avance"):
                        style "pref_label"

                    bar value Preference("auto-forward time") style "slider"

            label _("Audio"):
                style "pref_label"

            hbox:
                style "pref_hbox"

                text _("Música"):
                    style "pref_text"

                bar value Preference("music volume") style "slider"

                textbutton _("Silenciar") style_prefix "check" action Preference("music mute", "toggle")

            hbox:
                style "pref_hbox"

                text _("Sonido"):
                    style "pref_text"

                bar value Preference("sound volume") style "slider"

                textbutton _("Silenciar") style_prefix "check" action Preference("sound mute", "toggle")

            hbox:
                style "pref_hbox"

                text _("Voz"):
                    style "pref_text"

                bar value Preference("voice volume") style "slider"

                textbutton _("Silenciar") style_prefix "check" action Preference("voice mute", "toggle")

            textbutton _("Silenciar todo") style_prefix "check" action Preference("all mute", "toggle")


################################################################################
## Historial.

## Fila del historial: hablante con su color, texto de la línea y (en partida,
## cuando la línea es alcanzable) un botón para rebobinar hasta ella.
screen vn_history_row(who, what, color, rid):

    window:
        style "history_window"

        vbox:
            spacing 2

            if who:

                text who:
                    style "history_name_text"
                    substitute False
                    color (color or gui.text_color)

            text renpy.filter_text_tags(what, allow=gui.history_allow_tags):
                style "history_text"
                substitute False

            if rid is not None:

                textbutton _("Ir a esta línea"):
                    style "history_jump"
                    text_style "history_jump_text"
                    action RollbackToIdentifier(rid)
                    sensitive (renpy.get_identifier_checkpoints(rid) is not None)


screen history():

    tag menu
    predict False

    use game_menu(_("Historial"), scroll="viewport", yinitial=1.0):

        vbox:
            style_prefix "history"
            spacing 8

            ## Evita un bug de caché en Ren'Py cuando se muestra el historial
            ## la primera vez.
            $ _("El historial está vacío.")

            if main_menu:

                ## Fuera de partida no hay rebobinado: se muestra el registro
                ## persistente acumulado entre sesiones (sólo lectura).
                for h in persistent.vn_history_log:

                    use vn_history_row(h.get("who"), h.get("what"), h.get("who_color"), None)

                if not persistent.vn_history_log:

                    text _("El historial está vacío.")

                if persistent.vn_history_log:

                    textbutton _("Borrar historial"):
                        style "history_jump"
                        text_style "history_jump_text"
                        action Confirm(
                            _("¿Borrar el historial guardado?"),
                            Function(vn_history_clear))

            else:

                ## En partida: el diálogo de la sesión actual, con saltos.
                for h in _history_list:

                    use vn_history_row(h.who, h.what, (h.who_args or {}).get("color"), h.rollback_identifier)

                if not _history_list:

                    text _("El historial está vacío.")


################################################################################
## Acerca de.

screen about():

    tag menu

    use game_menu(_("Acerca de"), scroll="viewport"):

        vbox:
            spacing 12

            text "[config.name!t] — versión [config.version]":
                style "pref_label"

            text _("Novela visual isekai oscura con múltiples finales. Compatible con conjuntos de imágenes generados por Nano Banana, MiniMax y Qwen (v1-v3) con respaldo automático.") style "help_text"

            text _("Hecho con el motor Ren'Py, libre y gratuito.") style "help_text"

            text _("Este programa contiene software libre cuyas licencias incluyen la GNU Lesser General Public License.\nLista completa: https://www.renpy.org/l/license/"):
                style "help_text"


################################################################################
## Ayuda.

screen help():

    tag menu

    use game_menu(_("Ayuda"), scroll="viewport"):

        vbox:
            spacing 8

            label _("Controles del teclado"):
                style "help_label"

            text _("Intro o clic — Avanzar el diálogo.\nEspacio — Omitir rápido.\nCtrl — Omitir (mantener).\nRueda arriba / RePág — Rebobinar.\nEsc / Clic derecho — Menú de juego.\nh — Ocultar la interfaz.\nv — Voz sintética (accesibilidad).\nS — Captura de pantalla."):
                style "help_text"

            label _("Controles del ratón"):
                style "help_label"

            text _("Clic izquierdo — Avanzar.\nRueda — Rebobinar / avanzar.\nClic derecho — Menú de juego."):
                style "help_text"

            label _("Controles táctiles"):
                style "help_label"

            text _("Tocar la pantalla — Avanzar.\nDeslizar abajo — Menú de juego."):
                style "help_text"


################################################################################
## Indicador de omisión.

screen skip_indicator():

    zorder 100

    text _("Omitiendo"):
        style "skip_text"


################################################################################
## Notificaciones.

transform notify_transform:
    alpha 0.0
    easein 0.25 alpha 1.0
    on hide:
        easeout 0.5 alpha 0.0

screen notify(message=None):

    zorder 100

    text message:
        style "notify_text"
        at notify_transform


################################################################################
## Pantalla de confirmación (Sí / No).

screen confirm(message, yes_action, no_action):

    style_prefix "confirm"

    modal True

    add gui.overlay_background

    frame:

        vbox:
            spacing 20

            label _(message):
                style "confirm_prompt"

            hbox:
                style "confirm_hbox"

                textbutton _("Sí") action yes_action
                textbutton _("No") action no_action

    ## Teclado.
    key "K_RETURN" action yes_action
    key "K_SPACE" action yes_action
    key "K_ESCAPE" action no_action


################################################################################
## Pantalla final de la novela: volver al inicio (menú principal).

screen vn_fin_menu():

    vbox:
        style_prefix "navigation"
        xalign 0.5
        yalign 0.9

        textbutton _("Volver al inicio") action MainMenu(confirm=False)
