################################################################################
## bgm.rpy — Música de fondo: menú principal, escenas y decisiones.
##
## Las pistas viven en guion/bgm/*.mp3 y build.sh las convierte a
## game/audio/bgm/*.ogg en cada compilación (los .ogg NO se suben a git).
## El mapeo escena → pista es el de guion/00_musica_bgm.md §4 (copiado aquí
## para que el juego no dependa del markdown).
##
##   - Menú principal : bgm_00_menu_ceniza_y_corona (config.main_menu_music)
##   - Cada escena    : su pista al entrar en el label de escena (a0_e1_1, …)
##   - Decisiones     : bgm_00_silencio_tenso mientras se muestra el menú
##
## Si una pista todavía no existe (renders/música sin terminar), se mantiene
## la que está sonando; nunca se produce un error por un audio ausente.

init -8 python:

    ## (especificaciones de escenas, pista) según guion/00_musica_bgm.md §4.
    ## Cada especificación es:
    ##   - tupla (inicio, fin): rango inclusivo sobre el orden canónico de
    ##     VN_SCENE_IDS (el fin puede ser prefijo: "a3_e4_4" cubre a3_e4_4a/b)
    ##   - cadena suelta:   "a2_e2_7"
    ##   - comodín:         "a7_e1_*"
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
        ## Nota: guion/00_musica_bgm.md §4 no cubre los finales malos
        ## a2_e6_2 ni a1_e6_4..a1_e6_6; se asignan a la pista de su
        ## escenografía (Ashwick y la huida de Brumalbajo).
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

    VN_BGM_MENU = "audio/bgm/bgm_00_menu_ceniza_y_corona.ogg"
    VN_BGM_CHOICE = "audio/bgm/bgm_00_silencio_tenso.ogg"
    VN_BGM_FADE = 1.5        # fadeout/fadein entre escenas
    VN_BGM_FADE_MENU = 0.8   # fadeout al entrar en un menú de decisiones

    ## Escena actual (clave de VN_SCENE_IDS), para restaurar su pista al
    ## cerrar un menú de decisiones.
    vn_current_scene_key = None

    if renpy.loadable(VN_BGM_MENU):
        config.main_menu_music = VN_BGM_MENU

    def vn_bgm_track_for(scene_key):
        """Ruta OGG de la pista de una escena, o None si no está disponible."""
        track = VN_BGM_BY_SCENE.get(scene_key)
        if not track:
            return None
        path = "audio/bgm/{}.ogg".format(track)
        return path if renpy.loadable(path) else None

    def vn_bgm_play(path, fadeout):
        """Reproduce una pista en bucle sin reiniciarla si ya suena."""
        if path:
            renpy.music.play(path, channel="music", fadeout=fadeout,
                             fadein=VN_BGM_FADE, loop=True, if_changed=True)

    def vn_bgm_label_callback(name, abnormal):
        """Hook de config.label_callback: cada label de escena (a0_e1_1, …)
        cambia la música a su pista."""
        if name in VN_BGM_BY_SCENE:
            store.vn_current_scene_key = name
            vn_bgm_play(vn_bgm_track_for(name), VN_BGM_FADE)

    config.label_callback = vn_bgm_label_callback

    def vn_bgm_on_choice():
        """Menú de decisiones: silencio tenso (si existe la pista)."""
        if renpy.loadable(VN_BGM_CHOICE):
            vn_bgm_play(VN_BGM_CHOICE, VN_BGM_FADE_MENU)

    def vn_bgm_restore_scene():
        """Al cerrar el menú: vuelve a la pista de la escena actual."""
        vn_bgm_play(vn_bgm_track_for(store.vn_current_scene_key),
                    VN_BGM_FADE_MENU)
