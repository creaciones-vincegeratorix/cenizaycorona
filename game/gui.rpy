################################################################################
## gui.rpy — Variables y estilos de la interfaz de Visual Novel AI.
##
## Basado en el esqueleto estándar de Ren'Py, pero SIN imágenes: todos los
## elementos se construyen con colores, para que el repositorio contenga
## sólo código. Cuando quieras personalizarlo, coloca imágenes en game/gui/
## y referencialas aquí o en screens.rpy.

init python:
    gui.init(1280, 720)

################################################################################
## Colores.

define gui.accent_color = '#e0588f'
define gui.idle_color = '#9a9ab0'
define gui.idle_small_color = '#7a7a92'
define gui.hover_color = '#ffd2e2'
define gui.selected_color = '#ffffff'
define gui.insensitive_color = '#9a9ab07f'

define gui.text_color = '#f2f2f7'
define gui.interface_text_color = '#f2f2f7'
define gui.name_text_color = '#ffffff'

## Fondos.
define gui.main_menu_background = '#14121f'
define gui.game_menu_background = '#14121f'
define gui.textbox_background = '#0d0b16c8'
define gui.frame_background = '#1b1830d9'
define gui.overlay_background = '#00000099'

## Botones.
define gui.button_idle_background = '#2a2640c0'
define gui.button_hover_background = '#e0588f4d'
define gui.button_selected_background = '#e0588f80'

################################################################################
## Tamaños de texto.

define gui.text_size = 30
define gui.name_text_size = 34
define gui.interface_text_size = 26
define gui.label_text_size = 32
define gui.notify_text_size = 24
define gui.title_text_size = 60
define gui.quick_button_text_size = 20

################################################################################
## Disposición.

## Ventana de diálogo.
define gui.textbox_yalign = 0.99

## Guardado / carga.
define gui.file_slot_cols = 2
define gui.file_slot_rows = 2
define gui.slot_button_width = 380
define gui.slot_button_height = 240

## Preferencias.
define gui.slider_width = 400

################################################################################
## Estilos.

## Ventana de diálogo --------------------------------------------------------

style window:
    xalign 0.5
    xfill True
    yalign gui.textbox_yalign
    background gui.textbox_background
    xpadding 80
    top_padding 26
    bottom_padding 60

style say_window is window

style say_label:
    color gui.name_text_color
    size gui.name_text_size
    bold True
    outlines [(2, '#000000aa', 0, 0)]

style say_dialogue:
    color gui.text_color
    size gui.text_size
    outlines [(1, '#00000080', 0, 0)]

style say_thought is say_dialogue

## Elecciones ------------------------------------------------------------------

style choice_vbox is vbox:
    xalign 0.5
    yalign 0.6
    spacing 14

style choice_button is button:
    xalign 0.5
    xsize 700
    background gui.button_idle_background
    hover_background gui.button_hover_background
    selected_background gui.button_selected_background
    xpadding 16
    ypadding 10

style choice_button_text is button_text:
    xalign 0.5
    idle_color gui.idle_color
    hover_color gui.hover_color
    selected_color gui.selected_color
    size gui.interface_text_size

## Entrada de texto --------------------------------------------------------------

style input_window is window

style input_vbox is vbox:
    xalign 0.5
    yalign 0.5
    spacing 14

style input_prompt:
    xalign 0.5
    color gui.text_color
    size gui.text_size

style input:
    xalign 0.5
    color gui.accent_color
    size gui.text_size

style input_input is input

## Menú principal ------------------------------------------------------------------

style main_menu_title:
    xalign 0.98
    yalign 0.06
    size gui.title_text_size
    color gui.accent_color
    outlines [(3, '#000000aa', 1, 2)]

style main_menu_version:
    xalign 0.98
    yalign 0.98
    size gui.interface_text_size
    color gui.idle_small_color

style main_menu_vbox is vbox:
    xalign 0.03
    yalign 0.92
    spacing 10

## Navegación ------------------------------------------------------------------------

style navigation_vbox is vbox:
    spacing 10

style navigation_button is button:
    size_group "navigation"
    background gui.button_idle_background
    hover_background gui.button_hover_background
    selected_background gui.button_selected_background
    insensitive_background '#2a264040'
    xpadding 14
    ypadding 9

style navigation_button_text is button_text:
    xalign 0.5
    idle_color gui.idle_color
    hover_color gui.hover_color
    selected_color gui.selected_color
    insensitive_color gui.insensitive_color
    size gui.interface_text_size

style return_button is button:
    background gui.button_idle_background
    hover_background gui.button_hover_background
    xpadding 14
    ypadding 9

style return_button_text is button_text:
    xalign 0.5
    idle_color gui.idle_color
    hover_color gui.hover_color
    selected_color gui.selected_color
    size gui.interface_text_size

## Menú de juego -----------------------------------------------------------------------

style game_menu_title:
    xalign 0.03
    yalign 0.05
    size gui.label_text_size
    color gui.selected_color

style game_menu_hbox is hbox:
    xalign 0.5
    yalign 0.52
    spacing 30

style game_menu_nav_vbox is vbox:
    yalign 0.0
    spacing 0

style game_menu_frame is frame:
    xsize 850
    ysize 620
    xpadding 24
    ypadding 24

## Menú rápido (parte inferior de la pantalla de diálogo) ---------------------------------

style quick_button is button:
    background None
    xpadding 8
    ypadding 3

style quick_button_text is button_text:
    size gui.quick_button_text_size
    idle_color gui.idle_small_color
    hover_color gui.hover_color
    selected_color gui.accent_color
    insensitive_color gui.insensitive_color

## Guardado / carga ------------------------------------------------------------------------

style page_button is button:
    background None
    xpadding 8
    ypadding 2

style page_button_text is button_text:
    size gui.interface_text_size
    idle_color gui.idle_color
    hover_color gui.hover_color
    selected_color gui.selected_color

style page_name:
    size gui.interface_text_size
    color gui.selected_color
    xalign 0.5

style slot_button is button:
    background gui.button_idle_background
    hover_background gui.button_hover_background
    selected_background gui.button_selected_background
    xsize gui.slot_button_width
    ysize gui.slot_button_height
    xpadding 8
    ypadding 8

style slot_vbox is vbox:
    spacing 4

style slot_time_text:
    xalign 0.5
    size 20
    color gui.idle_small_color

style slot_name_text:
    xalign 0.5
    size 20
    color gui.interface_text_color

## Preferencias -------------------------------------------------------------------------------

style pref_label:
    color gui.accent_color
    size gui.label_text_size
    top_padding 16
    bottom_padding 4

style pref_text:
    color gui.interface_text_color
    size gui.interface_text_size

style pref_hbox is hbox:
    yalign 0.5
    spacing 16

style slider is bar:
    xsize gui.slider_width
    ysize 22
    background '#2a2640'
    left_bar gui.accent_color
    right_bar '#1b1830'
    thumb '#f2f2f7'

style radio_button is button:
    background None
    xpadding 8
    ypadding 3

style radio_button_text is button_text:
    idle_color gui.idle_color
    hover_color gui.hover_color
    selected_color gui.selected_color
    size gui.interface_text_size

style check_button is button:
    background None
    xpadding 8
    ypadding 3

style check_button_text is button_text:
    idle_color gui.idle_color
    hover_color gui.hover_color
    selected_color gui.selected_color
    size gui.interface_text_size

## Historial ------------------------------------------------------------------------------------

style history_text:
    color gui.text_color
    size gui.interface_text_size

## Notificaciones / omitir ------------------------------------------------------------------------

style notify_text:
    xalign 0.5
    yalign 0.04
    size gui.notify_text_size
    color gui.selected_color
    background gui.frame_background
    xpadding 18
    ypadding 8

style skip_text:
    xalign 0.98
    yalign 0.02
    size gui.interface_text_size
    color gui.selected_color
    background gui.frame_background
    xpadding 18
    ypadding 8

## Confirmación -------------------------------------------------------------------------------------

style confirm_frame is frame:
    xalign 0.5
    yalign 0.5
    xpadding 40
    ypadding 30

style confirm_prompt:
    xalign 0.5
    text_align 0.5
    color gui.interface_text_color
    size gui.interface_text_size

style confirm_hbox is hbox:
    xalign 0.5
    spacing 30

style confirm_button is button:
    background gui.button_idle_background
    hover_background gui.button_hover_background
    selected_background gui.button_selected_background
    xpadding 20
    ypadding 9

style confirm_button_text is button_text:
    xalign 0.5
    idle_color gui.idle_color
    hover_color gui.hover_color
    selected_color gui.selected_color
    size gui.interface_text_size

## Ayuda / Acerca de ----------------------------------------------------------------------------------

style help_label:
    color gui.accent_color
    size gui.label_text_size
    top_padding 16
    bottom_padding 4

style help_text:
    color gui.interface_text_color
    size gui.interface_text_size
