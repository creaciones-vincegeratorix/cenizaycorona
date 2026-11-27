################################################################################
## gui.rpy — Variables y estilos de la interfaz de Ceniza y Corona.
##
## Interfaz por defecto en fondo oscuro con letras blancas, sin dependencia
## obligatoria de imágenes externas.

init python:
    gui.init(1280, 720)

    ## Grupo de fuentes común a TODOS los idiomas: DejaVuSans para latín y
    ## NotoSansJP como respaldo CJK. Sin esto, textos como "日本語" se ven como
    ## rectángulos (tofu) cuando el idioma activo es español o inglés, porque
    ## la fuente NotoSansJP sólo se aplicaba con el idioma japonés activo
    ## (game/tl/japanese/style.rpy, que conserva los saltos de línea CJK).
    from renpy.text.font import FontGroup

    vn_font_group = FontGroup()
    vn_font_group.add("DejaVuSans.ttf", 0, 0x2FFF)
    vn_font_group.add("fonts/NotoSansJP-Regular.otf", 0x3000, 0x10FFFF)

################################################################################
## Colores (fondo oscuro, letras blancas).

define gui.accent_color = '#c9a26d'
define gui.idle_color = '#d8d8de'
define gui.idle_small_color = '#b0b0ba'
define gui.hover_color = '#ffffff'
define gui.selected_color = '#ffffff'
define gui.insensitive_color = '#80808c7f'

define gui.text_color = '#ffffff'
define gui.interface_text_color = '#ffffff'
define gui.name_text_color = '#ffffff'

## Fondos oscuros (el menú principal usa la ilustración 00-menu-principal si existe).
define gui.main_menu_background = "vn_main_menu_bg"
define gui.game_menu_background = '#0a0a0c'
define gui.textbox_background = '#000000d9'
define gui.frame_background = '#121216eb'
define gui.overlay_background = '#000000cc'

## Botones sobre fondo oscuro.
define gui.button_idle_background = '#1a1a22e0'
define gui.button_hover_background = '#2e2c36f0'
define gui.button_selected_background = '#4a3d2bf0'

################################################################################
## Tamaños de texto.

define gui.text_size = 28
define gui.name_text_size = 32
define gui.interface_text_size = 24
define gui.label_text_size = 30
define gui.notify_text_size = 24
define gui.title_text_size = 58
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
define gui.slider_width = 360

################################################################################
## Estilos.

## Tipografía base (grupo latín + respaldo CJK, ver arriba).
style default:
    font vn_font_group

## Ventana de diálogo --------------------------------------------------------

style window:
    xalign 0.5
    xfill True
    yminimum 195
    yalign gui.textbox_yalign
    background gui.textbox_background
    xpadding 76
    top_padding 22
    bottom_padding 54

style say_window is window

style say_label:
    color gui.name_text_color
    size gui.name_text_size
    bold True
    outlines [(2, '#000000cc', 0, 0)]

style say_dialogue:
    color gui.text_color
    size gui.text_size
    outlines [(1, '#00000099', 0, 0)]

style say_thought is say_dialogue

## Elecciones ------------------------------------------------------------------

style choice_vbox is vbox:
    xalign 0.5
    yalign 0.5
    spacing 14

style choice_button is button:
    xalign 0.5
    xsize 860
    background gui.button_idle_background
    hover_background gui.button_hover_background
    selected_background gui.button_selected_background
    xpadding 22
    ypadding 12

style choice_button_text is button_text:
    xalign 0.5
    text_align 0.5
    idle_color gui.text_color
    hover_color gui.accent_color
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
    xalign 0.97
    yalign 0.06
    size gui.title_text_size
    color gui.text_color
    outlines [(3, '#000000cc', 1, 2)]

style main_menu_version:
    xalign 0.97
    yalign 0.97
    size gui.interface_text_size
    color gui.idle_small_color

style main_menu_vbox is vbox:
    xalign 0.04
    yalign 0.88
    spacing 8

## Navegación ------------------------------------------------------------------------

style navigation_vbox is vbox:
    spacing 8

style navigation_button is button:
    size_group "navigation"
    background gui.button_idle_background
    hover_background gui.button_hover_background
    selected_background gui.button_selected_background
    insensitive_background '#14141a66'
    xpadding 16
    ypadding 8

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
    xpadding 16
    ypadding 10

style return_button_text is button_text:
    xalign 0.5
    idle_color gui.idle_color
    hover_color gui.hover_color
    selected_color gui.selected_color
    size gui.interface_text_size

## Menú de juego -----------------------------------------------------------------------

style game_menu_title:
    xalign 0.03
    yalign 0.04
    size gui.label_text_size
    color gui.text_color

style game_menu_hbox is hbox:
    xalign 0.5
    yalign 0.54
    spacing 30

style game_menu_nav_vbox is vbox:
    yalign 0.0
    spacing 0

style game_menu_frame is frame:
    background gui.frame_background
    xsize 870
    ysize 610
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
    size 18
    color gui.idle_small_color

style slot_name_text:
    xalign 0.5
    size 18
    color gui.text_color

## Preferencias -------------------------------------------------------------------------------

style pref_label:
    color gui.accent_color
    size gui.label_text_size
    top_padding 14
    bottom_padding 4

style pref_text:
    color gui.text_color
    size gui.interface_text_size

style pref_note:
    color gui.idle_small_color
    size 20

style pref_hbox is hbox:
    yalign 0.5
    spacing 16

style slider is bar:
    xsize gui.slider_width
    ysize 22
    background '#1c1c24'
    left_bar gui.accent_color
    right_bar '#121218'
    thumb '#ffffff'

## Barras de scroll (viewports de Preferencias/Historial). Sin estas medidas,
## la barra por defecto se estira sobre todo el viewport y captura los clics
## del contenido.
style scrollbar is bar:
    ysize 14
    background '#1c1c24'
    left_bar gui.accent_color
    right_bar '#121218'
    thumb '#ffffff'

style vscrollbar is scrollbar:
    xsize 14

style radio_button is button:
    background gui.button_idle_background
    hover_background gui.button_hover_background
    selected_background gui.button_selected_background
    xpadding 14
    ypadding 7

style radio_button_text is button_text:
    idle_color gui.idle_color
    hover_color gui.hover_color
    selected_color gui.selected_color
    size gui.interface_text_size

style check_button is button:
    background None
    xpadding 8
    ypadding 4

style check_button_text is button_text:
    idle_color gui.idle_color
    hover_color gui.hover_color
    selected_color gui.accent_color
    size gui.interface_text_size

## Historial ------------------------------------------------------------------------------------

## Etiquetas de texto conservadas en el historial (el resto se filtran).
define gui.history_allow_tags = { "alt", "noalt", "rt", "rb", "art", "i" }

style history_window is window:
    background None
    xalign 0.0
    xfill True
    yminimum 0
    xpadding 10
    ypadding 6

style history_name_text:
    color gui.text_color
    size gui.interface_text_size
    bold True

style history_text:
    color gui.text_color
    size gui.interface_text_size

style history_jump is button:
    background None
    xpadding 8
    ypadding 2

style history_jump_text is button_text:
    size gui.quick_button_text_size
    idle_color gui.accent_color
    hover_color gui.hover_color
    selected_color gui.selected_color
    insensitive_color gui.insensitive_color

## Notificaciones / omitir ------------------------------------------------------------------------

style notify_text:
    xalign 0.5
    yalign 0.04
    size gui.notify_text_size
    color gui.text_color
    background gui.frame_background
    xpadding 18
    ypadding 8

style skip_text:
    xalign 0.98
    yalign 0.02
    size gui.interface_text_size
    color gui.text_color
    background gui.frame_background
    xpadding 18
    ypadding 8

## Confirmación -------------------------------------------------------------------------------------

style confirm_frame is frame:
    background gui.frame_background
    xalign 0.5
    yalign 0.5
    xpadding 40
    ypadding 30

style confirm_prompt:
    xalign 0.5
    text_align 0.5
    color gui.text_color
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
    color gui.text_color
    size gui.interface_text_size

## Tarjetas de título de arco / final ---------------------------------------------------------------

style card_title:
    xalign 0.5
    text_align 0.5
    color gui.text_color
    size 48
    bold True

style card_subtitle:
    xalign 0.5
    text_align 0.5
    color gui.accent_color
    size 28

## Galería y Sala de música ---------------------------------------------------------------------------

style gallery_tab_button is button:
    background gui.button_idle_background
    hover_background gui.button_hover_background
    selected_background gui.button_selected_background
    insensitive_background '#14141a66'
    xpadding 12
    ypadding 5

style gallery_tab_button_text is button_text:
    idle_color gui.idle_color
    hover_color gui.hover_color
    selected_color gui.selected_color
    insensitive_color gui.insensitive_color
    size 18

style gallery_card_button is button:
    background gui.button_idle_background
    hover_background gui.button_hover_background
    insensitive_background '#111116aa'
    xsize 256
    ysize 186
    xpadding 8
    ypadding 8

style gallery_card_title:
    size 16
    color gui.text_color
    xalign 0.5
    text_align 0.5

style gallery_card_locked:
    size 18
    color gui.insensitive_color
    xalign 0.5
    yalign 0.5
    text_align 0.5

style gallery_hud_frame is frame:
    background '#0a0a0cd9'
    xfill True
    xpadding 20
    ypadding 10

style bgm_now_frame is frame:
    background '#16161df0'
    xfill True
    xpadding 14
    ypadding 10

style bgm_now_title:
    size 22
    color gui.accent_color
    bold True

style bgm_now_idle:
    size 20
    color gui.idle_small_color

style bgm_track_button is button:
    background gui.button_idle_background
    hover_background gui.button_hover_background
    selected_background gui.button_selected_background
    insensitive_background '#14141a55'
    xpadding 14
    ypadding 9

style bgm_track_num:
    size 18
    color gui.idle_small_color
    min_width 34

style bgm_track_title:
    size 20
    color gui.text_color

style bgm_track_playing:
    size 18
    color gui.accent_color
    bold True
