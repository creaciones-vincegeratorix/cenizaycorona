################################################################################
## bgm.rpy — Música de fondo (Opus): menú principal, escenas, decisiones y sala BGM.
##
## Las 48 pistas viven en guion/bgm/*.mp3 y build.sh las convierte a
## game/audio/bgm/*.opus en cada compilación (los .opus NO se suben a git).
## El mapeo escena → pista es el de guion/00_musica_bgm.md §4.
##
##   - Menú principal : bgm_00_menu_ceniza_y_corona (config.main_menu_music)
##   - Cada escena    : su pista al entrar en el label de escena (a0_e1_1, …)
##   - Decisiones     : bgm_00_silencio_tenso mientras se muestra el menú
##   - Sala de música : pantalla `music_room` para escuchar las 48 pistas
##
## Si una pista no existe, se mantiene la que está sonando sin producir errores.

init -8 python:

    ## (especificaciones de escenas, pista) según guion/00_musica_bgm.md §4.
    VN_BGM_ROWS = [
        ((("a0_e1_1", "a0_e1_4"), ("a0_e2_3", "a0_e2_4")), "bgm_a0_celda_y_tramites"),
        ((("a0_e2_1", "a0_e2_2"),),                          "bgm_a0_tokio_viajero"),
        ((("a0_e3_1", "a0_e3_3"),),                          "bgm_a0_corredor_y_horca"),
        ((("a0_e4_1", "a0_e4_1"),),                          "bgm_a0_el_umbral"),
        ((("a1_e1_1", "a1_e2_5"),),                          "bgm_a1_camino_y_ermita"),
        ((("a1_e3_1", "a1_e4_1"),),                          "bgm_a1_casa_de_liria"),
        ((("a1_e4_2", "a1_e4_6"),),                          "bgm_a1_noche_y_silencio"),
        ((("a1_e5_1", "a1_e5_3"),),                          "bgm_a1_la_campana_aldea"),
        ((("a1_e6_1", "a1_e6_6"),),                          "bgm_a1_huida_brumalbajo"),
        ((("a2_e1_1", "a2_e1_6"),),                          "bgm_a2_valle_y_vado"),
        ((("a2_e2_1", "a2_e2_5"), "a2_e2_7",
          ("a2_e6_1", "a2_e6_2"), ("a2_e6_4", "a2_e6_4")),   "bgm_a2_ashwick_mercado"),
        ((("a2_e2_6", "a2_e2_6"), ("a2_e3_1", "a2_e3_7"),
          ("a2_e5_1", "a2_e5_5")),                           "bgm_a2_gremio_y_taberna"),
        ((("a2_e4_1", "a2_e4_5"),),                          "bgm_a2_el_garm_caza"),
        (("a2_e5_6", ("a2_e6_3", "a2_e6_3")),                "bgm_a2_camino_salinas"),
        ((("a3_e1_1", "a3_e1_3"),),                          "bgm_a3_zanto_y_cruce_mar"),
        ((("a3_e1_4", "a3_e1_4"), ("a3_e2_1", "a3_e2_1"),
          ("a3_e3_3", "a3_e3_3")),                           "bgm_a3_puerto_viento_puente"),
        ((("a3_e2_2", "a3_e2_3"), ("a3_e3_1", "a3_e3_2")),   "bgm_a3_salvamento_sera"),
        ((("a3_e4_1", "a3_e4_4"),),                          "bgm_a3_cueva_pasado_sera"),
        ((("a3_e5_1", "a3_e5_4"),),                          "bgm_a3_carretera_ceniza_tierras"),
        ((("a3_e6_1", "a3_e7_5"),),                          "bgm_a3_primer_banquete_ojos"),
        ((("a4_e1_1", "a4_e1_6"),),                          "bgm_a4_llanuras_gaslow_duelos"),
        ((("a4_e2_1", "a4_e2_3"),),                          "bgm_a4_crater_rikarisu"),
        ((("a4_e3_1", "a4_e4_3"),),                          "bgm_a4_corte_de_vorgath"),
        ((("a4_e5_1", "a4_e6_3"),),                          "bgm_a4_la_punalada_transposicion"),
        ((("a4_e7_1", "a4_e7_3"),),                          "bgm_a4_amantes_de_ceniza"),
        ((("a5_e1_1", "a5_e1_3"), ("a5_e7_1", "a5_e7_1")),   "bgm_a5_consejo_contabilidad"),
        ((("a5_e2_1", "a5_e2_5"),),                          "bgm_a5_primera_aldea_ocupacion"),
        ((("a5_e3_1", "a5_e3_3"),),                          "bgm_a5_millishion_coalicion"),
        ((("a5_e4_1", "a5_e4_3"),),                          "bgm_a5_romelia_logistica"),
        ((("a5_e5_1", "a5_e5_3"),),                          "bgm_a5_batalla_brumalbajo"),
        ((("a5_e6_1", "a5_e6_2"),),                          "bgm_a5_fortaleza_piedra_nieve"),
        ((("a6_e1_1", "a6_e2_3"),),                          "bgm_a6_palacio_asura_corona"),
        ((("a6_e3_1", "a6_e3_3"),),                          "bgm_a6_resistencia_y_sombra"),
        ((("a6_e4_1", "a6_e5_3"),),                          "bgm_a6_eternidad_y_notas"),
        ((("a6b_e1_1", "a6b_e1_4"),),                        "bgm_a6b_convocacion_catedral"),
        ((("a6b_e2_1", "a6b_e2_4"),),                        "bgm_a6b_cuartel_y_sabia"),
        ((("a6b_e3_1", "a6b_e3_4"),),                        "bgm_a6b_campana_tarem_desfiladero"),
        ((("a6b_e4_1", "a6b_e4_6"),),                        "bgm_a6b_asalto_trono_final"),
        ((("a6b_e5_1", "a6b_e5_4"),),                        "bgm_a6b_luz_que_cuesta"),
        ((("a6c_e1_1", "a6c_e1_5"),),                        "bgm_a6c_paso_del_lamento"),
        ((("a6c_e2_1", "a6c_e3_2"),),                        "bgm_a6c_tienda_punalada"),
        ((("a6c_e4_1", "a6c_e4_5"),),                        "bgm_a6c_tratado_en_liria"),
        ((("a6c_e5_1", "a6c_e5_1"),),                        "bgm_a6c_epilogo_la_que_firma"),
        (("a7_e1_*", "a7_e2_*", "a7_e5_*"),                  "bgm_a7_cadalso_y_jaula"),
        (("a7_e3_*", "a7_e4_*"),                             "bgm_a7_barranco_y_crater_fin"),
        ((("a7_e6_1", "a7_e6_2"),),                          "bgm_a7_locura_dos_voces"),
    ]

    def vn_bgm_build_map(rows):
        """Expande VN_BGM_ROWS a {clave_de_escena: id_de_pista}."""
        order = list(VN_SCENE_IDS)
        mapping = {}
        for specs, track in rows:
            keys = []
            for spec in specs:
                if isinstance(spec, str):
                    if spec.endswith("*"):
                        prefix = spec[:-1]
                        keys += [k for k in order if k.startswith(prefix)]
                    elif spec in VN_SCENE_IDS:
                        keys.append(spec)
                else:
                    start, end = spec
                    begin = next((i for i, k in enumerate(order)
                                  if k == start or k.startswith(start)), None)
                    finish = max([i for i, k in enumerate(order)
                                  if k == end or k.startswith(end)] or [-1])
                    if begin is not None and finish >= begin:
                        keys += order[begin:finish + 1]
            for key in keys:
                mapping[key] = track
        return mapping

    VN_BGM_BY_SCENE = vn_bgm_build_map(VN_BGM_ROWS)

    VN_BGM_FADE = 1.5        # fadeout/fadein entre escenas
    VN_BGM_FADE_MENU = 0.8   # fadeout al entrar en un menú de decisiones

    ## Escena actual (clave de VN_SCENE_IDS), para restaurar su pista al
    ## cerrar un menú de decisiones o la sala de música.
    vn_current_scene_key = None
    vn_bgm_room_current = None

    def vn_bgm_find_path(track_id):
        """Resuelve la ruta de una pista BGM (.opus preferido, .ogg respaldo)."""
        if not track_id:
            return None
        for ext in ("opus", "ogg"):
            path = "audio/bgm/{}.{}".format(track_id, ext)
            if renpy.loadable(path):
                return path
        return None

    VN_BGM_MENU = vn_bgm_find_path("bgm_00_menu_ceniza_y_corona")
    VN_BGM_CHOICE = vn_bgm_find_path("bgm_00_silencio_tenso")

    if VN_BGM_MENU:
        config.main_menu_music = VN_BGM_MENU

    def vn_bgm_track_for(scene_key):
        """Ruta Opus/OGG de la pista de una escena, o None si no está disponible."""
        track = VN_BGM_BY_SCENE.get(scene_key)
        return vn_bgm_find_path(track)

    def vn_bgm_play(path, fadeout):
        """Reproduce una pista en bucle sin reiniciarla si ya suena."""
        if path:
            renpy.music.play(path, channel="music", fadeout=fadeout,
                             fadein=VN_BGM_FADE, loop=True, if_changed=True)

    def vn_bgm_play_menu():
        """Reproduce la música del menú principal si existe."""
        path = vn_bgm_find_path("bgm_00_menu_ceniza_y_corona")
        if path:
            renpy.music.play(path, channel="music", fadeout=0.6,
                             fadein=0.8, loop=True, if_changed=True)

    def vn_bgm_label_callback(name, abnormal):
        """Hook de config.label_callback: actualiza la BGM y registra escenas
        vistas en partida real para la Galería."""
        if name in VN_BGM_BY_SCENE:
            store.vn_current_scene_key = name
            vn_bgm_play(vn_bgm_track_for(name), VN_BGM_FADE)
        if name in VN_SCENE_IDS:
            fn = getattr(store, "vn_gallery_record_scene", None)
            if fn is not None:
                fn(name)

    config.label_callback = vn_bgm_label_callback

    def vn_bgm_on_choice():
        """Menú de decisiones: silencio tenso (si existe la pista)."""
        path = vn_bgm_find_path("bgm_00_silencio_tenso")
        if path:
            vn_bgm_play(path, VN_BGM_FADE_MENU)

    def vn_bgm_restore_scene():
        """Al cerrar el menú: vuelve a la pista de la escena actual."""
        vn_bgm_play(vn_bgm_track_for(store.vn_current_scene_key),
                    VN_BGM_FADE_MENU)

    ## Catálogo completo de las 48 pistas BGM (para el menú de música).
    ## Se evalúa dinámicamente para que los títulos respondan al cambio de idioma.
    def vn_bgm_arcs():
        return [
            ("all",     _("Todas")),
            ("sistema", _("Sistema")),
            ("0",       _("Arco 0")),
            ("1",       _("Arco 1")),
            ("2",       _("Arco 2")),
            ("3",       _("Arco 3")),
            ("4",       _("Arco 4")),
            ("5",       _("Arco 5")),
            ("6",       _("Arco 6")),
            ("6b",      _("Arco 6b")),
            ("6c",      _("Arco 6c")),
            ("7",       _("Arco 7")),
        ]

    def vn_bgm_catalog():
        return [
            ("bgm_00_menu_ceniza_y_corona",      "sistema", _("Menú Principal (Ceniza y Corona)")),
            ("bgm_00_silencio_tenso",            "sistema", _("Decisiones Críticas y Cortes a Negro")),
            ("bgm_a0_celda_y_tramites",          "0",       _("Celda número 4 y Oficina de Trámites")),
            ("bgm_a0_tokio_viajero",             "0",       _("El Tren de las 7:42 y el Apartamento en Kita")),
            ("bgm_a0_corredor_y_horca",          "0",       _("El Corredor de la Muerte y la Horca")),
            ("bgm_a0_el_umbral",                 "0",       _("El Quirófano del Otro Mundo")),
            ("bgm_a1_camino_y_ermita",           "1",       _("Orilla del Camino y la Ermita")),
            ("bgm_a1_casa_de_liria",             "1",       _("La Casa del Cura en Liria")),
            ("bgm_a1_noche_y_silencio",          "1",       _("La Noche del Cuarto y el Testimonio")),
            ("bgm_a1_la_campana_aldea",          "1",       _("La Campana de la Parroquia")),
            ("bgm_a1_huida_brumalbajo",          "1",       _("La Huida por Brumalbajo")),
            ("bgm_a2_valle_y_vado",              "2",       _("El Valle de Brumalbajo y el Vado")),
            ("bgm_a2_ashwick_mercado",           "2",       _("Ashwick: La Muralla y el Mercado")),
            ("bgm_a2_gremio_y_taberna",          "2",       _("El Gremio de Aventureros y El Grifo Roto")),
            ("bgm_a2_el_garm_caza",              "2",       _("El Ataque del Garm y Devorar")),
            ("bgm_a2_camino_salinas",            "2",       _("El Camino de las Salinas bajo Luna Nueva")),
            ("bgm_a3_zanto_y_cruce_mar",         "3",       _("Puerto Zanto y el Cruce del Mar Negro")),
            ("bgm_a3_puerto_viento_puente",      "3",       _("Puerto Viento y la Mujer del Puente")),
            ("bgm_a3_salvamento_sera",           "3",       _("Los Cazadores y la Mujer que Cae del Puente")),
            ("bgm_a3_cueva_pasado_sera",         "3",       _("La Cueva de Cobre y el Pasado de Sera")),
            ("bgm_a3_carretera_ceniza_tierras",  "3",       _("Carretera de Ceniza y Tierras Demoníacas")),
            ("bgm_a3_primer_banquete_ojos",      "3",       _("El Primer Banquete y los Ojos Demoníacos")),
            ("bgm_a4_llanuras_gaslow_duelos",    "4",       _("Llanuras de Gaslow y Duelos Tribales")),
            ("bgm_a4_crater_rikarisu",           "4",       _("El Cráter de Rikarisu")),
            ("bgm_a4_corte_de_vorgath",          "4",       _("El Salón sin Techo y la Luna Verde")),
            ("bgm_a4_la_punalada_transposicion", "4",       _("La Puñalada y la Transposición")),
            ("bgm_a4_amantes_de_ceniza",         "4",       _("La Mañana del Trono y la Señora de la Maldad")),
            ("bgm_a5_consejo_contabilidad",      "5",       _("La Garganta del Trono y la Contabilidad")),
            ("bgm_a5_primera_aldea_ocupacion",   "5",       _("La Primera Aldea: Ultimátum y Balanza")),
            ("bgm_a5_millishion_coalicion",      "5",       _("Millishion y la Coalición del Sur")),
            ("bgm_a5_romelia_logistica",         "5",       _("El Barco de la Condesa Romelia")),
            ("bgm_a5_batalla_brumalbajo",        "5",       _("La Batalla del Valle de Brumalbajo")),
            ("bgm_a5_fortaleza_piedra_nieve",    "5",       _("El Asedio Nocturno de Piedra Nieve")),
            ("bgm_a6_palacio_asura_corona",      "6",       _("Palacio de Asura y Cancillería de la Ceniza")),
            ("bgm_a6_resistencia_y_sombra",      "6",       _("El Archivo de la Resistencia")),
            ("bgm_a6_eternidad_y_notas",         "6",       _("La Eternidad y las Notas")),
            ("bgm_a6b_convocacion_catedral",     "6b",      _("La Convocación en la Catedral")),
            ("bgm_a6b_cuartel_y_sabia",          "6b",      _("El Cuartel y el Estudio de Veyra")),
            ("bgm_a6b_campana_tarem_desfiladero","6b",      _("La Campaña: Tarem y el Desfiladero")),
            ("bgm_a6b_asalto_trono_final",       "6b",      _("La Caída de Rikarisu y el Combate Final")),
            ("bgm_a6b_luz_que_cuesta",           "6b",      _("La Luz que Cuesta")),
            ("bgm_a6c_paso_del_lamento",         "6c",      _("El Paso del Lamento")),
            ("bgm_a6c_tienda_punalada",          "6c",      _("La Tienda del Señor y la Puñalada Despacio")),
            ("bgm_a6c_tratado_en_liria",         "6c",      _("El Tratado sobre las Ruinas de Liria")),
            ("bgm_a6c_epilogo_la_que_firma",     "6c",      _("Epílogo: La que Firma")),
            ("bgm_a7_cadalso_y_jaula",           "7",       _("El Cadalso, la Jaula y el Patio")),
            ("bgm_a7_barranco_y_crater_fin",     "7",       _("El Barranco Seco y el Borde del Cráter")),
            ("bgm_a7_locura_dos_voces",          "7",       _("Locura Final: Dos Voces en un Hueso")),
        ]

    def vn_bgm_tracks_for_arc(arc_filter="all"):
        tracks = vn_bgm_catalog()
        if arc_filter == "all":
            return tracks
        return [t for t in tracks if t[1] == arc_filter]

    def vn_bgm_room_title(track_id):
        if not track_id:
            return None
        for tid, _, title in vn_bgm_catalog():
            if tid == track_id:
                return title
        return track_id

    def vn_bgm_room_play(track_id):
        path = vn_bgm_find_path(track_id)
        if path:
            store.vn_bgm_room_current = track_id
            renpy.music.play(path, channel="music", fadeout=0.25,
                             fadein=0.25, loop=True, if_changed=False)
            renpy.restart_interaction()

    def vn_bgm_room_stop():
        store.vn_bgm_room_current = None
        renpy.music.stop(channel="music", fadeout=0.3)
        renpy.restart_interaction()

    def vn_bgm_room_step(delta, arc_filter="all"):
        tracks = [t for t in vn_bgm_tracks_for_arc(arc_filter) if vn_bgm_find_path(t[0])]
        if not tracks:
            return
        ids = [t[0] for t in tracks]
        if store.vn_bgm_room_current in ids:
            idx = (ids.index(store.vn_bgm_room_current) + delta) % len(ids)
        else:
            idx = 0 if delta >= 0 else len(ids) - 1
        vn_bgm_room_play(ids[idx])

    def vn_bgm_room_restore():
        """Restaura la música apropiada al salir de la sala BGM."""
        store.vn_bgm_room_current = None
        if getattr(store, "main_menu", True):
            vn_bgm_play_menu()
        else:
            vn_bgm_restore_scene()


screen music_room():

    tag menu

    default selected_arc = "all"

    on "hide" action Function(vn_bgm_room_restore)

    use game_menu(_("Música")):

        vbox:
            spacing 12
            xfill True
            yfill True

            ## Barra de reproducción actual y controles
            frame:
                style "bgm_now_frame"

                hbox:
                    spacing 12
                    xfill True
                    yalign 0.5

                    vbox:
                        spacing 2
                        xfill True

                        text _("Reproduciendo"):
                            style "pref_note"

                        if vn_bgm_room_current:
                            text vn_bgm_room_title(vn_bgm_room_current):
                                style "bgm_now_title"
                        else:
                            text _("Selecciona una pista para escuchar"):
                                style "bgm_now_idle"

                    hbox:
                        spacing 8
                        yalign 0.5

                        textbutton _("<"):
                            style "gallery_tab_button"
                            text_style "gallery_tab_button_text"
                            action Function(vn_bgm_room_step, -1, selected_arc)

                        textbutton _("Detener"):
                            style "gallery_tab_button"
                            text_style "gallery_tab_button_text"
                            sensitive (vn_bgm_room_current is not None)
                            action Function(vn_bgm_room_stop)

                        textbutton _(">"):
                            style "gallery_tab_button"
                            text_style "gallery_tab_button_text"
                            action Function(vn_bgm_room_step, 1, selected_arc)

            ## Filtro por arco
            hbox:
                spacing 6
                box_wrap True

                for arc_id, arc_label in vn_bgm_arcs():
                    textbutton arc_label:
                        style "gallery_tab_button"
                        text_style "gallery_tab_button_text"
                        action SetScreenVariable("selected_arc", arc_id)
                        selected (selected_arc == arc_id)

            ## Lista desplazable de pistas
            viewport:
                scrollbars "vertical"
                mousewheel True
                draggable True
                xfill True
                yfill True

                vbox:
                    spacing 6
                    xfill True

                    $ _bgm_tracks = vn_bgm_tracks_for_arc(selected_arc)
                    for _idx, (_tid, _aid, _title) in enumerate(_bgm_tracks, 1):
                        $ _avail = vn_bgm_find_path(_tid) is not None
                        $ _is_cur = (vn_bgm_room_current == _tid)

                        button:
                            style "bgm_track_button"
                            xfill True
                            sensitive _avail
                            selected _is_cur
                            action Function(vn_bgm_room_play, _tid)

                            hbox:
                                spacing 12
                                xfill True
                                yalign 0.5

                                text ("{:02d}".format(_idx)):
                                    style "bgm_track_num"

                                text _title:
                                    style "bgm_track_title"

                                if _is_cur:
                                    text _("En curso"):
                                        style "bgm_track_playing"
                                        xalign 1.0
