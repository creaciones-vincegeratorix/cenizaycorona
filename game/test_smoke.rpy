################################################################################
## test_smoke.rpy — Prueba automatizada headless (smoke test) de Ceniza y Corona.
##
## Ejecutar con: ./build.sh --target desktop --test
## o directamente: renpy.sh <proyecto> test smoke

testsuite smoke:

    setup:
        $ _test.timeout = 35.0
        $ renpy.change_language(None)
        $ persistent.vn_seen_scenes = []
        $ persistent.vn_seen_scene_fgs = {}
        $ persistent.image_set = "nanobanana"
        ## El selector de idioma del primer arranque (o el menú si ya eligió).
        skip until screen "language_select" or screen "main_menu"
        if screen "language_select":
            click "Español"
        skip until screen "main_menu"

    teardown:
        exit

    testcase full_flow:

        assert screen "main_menu"

        ## Verificar assets clave de v2.0.0: menú, 48 BGM Opus, 5 videos,
        ## 222 escenas y 18 personajes FG con orden/respaldo (nanobanana -> minimax -> qwen v1..v3).
        assert eval (vn_main_menu_bg_path() is not None)
        assert eval (vn_get_image_set() == "nanobanana")
        assert eval (vn_fallback_chain() == ["nanobanana", "minimax", "qwen-v1", "qwen-v2", "qwen-v3"])
        assert eval (vn_resolve_render_with_set("scene", "a0-e1.1-s1-celda-numero-4")[1] == "nanobanana")
        assert eval (vn_resolve_render_with_set("scene", "a4-e1.1-s1-llanuras-de-gaslow")[1] == "nanobanana")
        assert eval (vn_resolve_render_with_set("scene", "a3-e3.1-s1-segundo-grupo")[1] == "nanobanana")
        assert eval (vn_resolve_render_with_set("fg", "eberardo")[1] == "nanobanana")
        assert eval (vn_resolve_render_with_set("fg", "anselmo")[1] == "nanobanana")
        assert eval (vn_resolve_render_with_set("fg", "anselmo", model_key="minimax", fallback=False)[1] == "minimax")
        assert eval (vn_resolve_render_with_set("fg", "anselmo", model_key="qwen-v1", fallback=False)[1] == "qwen-v1")
        assert eval (all(vn_resolve_render_path("scene", sid) is not None for sid in VN_SCENE_IDS.values()))
        assert eval (all(vn_resolve_render_path("fg", ck) is not None for ck in VN_FG_CHARS))
        assert eval (all(vn_bgm_find_path(t[0]) is not None for t in vn_bgm_catalog()))
        assert eval (len(vn_bgm_catalog()) == 48)
        assert eval (all(vn_video_path(v) is not None for v in (
            "vid_00_intro", "vid_00_promo_16x9", "vid_a6_overlord",
            "vid_a6b_heroe_victoria", "vid_a6c_heroe_muerte_paz")))

        ## Preferencias: comprobar selector de conjunto de imágenes
        ## (nanobanana, minimax, qwen-v1/v2/v3).
        run ShowMenu("preferences")
        pause until screen "preferences"
        run SetField(persistent, "image_set", "minimax")
        assert eval (persistent.image_set == "minimax")
        run SetField(persistent, "image_set", "qwen-v3")
        assert eval (persistent.image_set == "qwen-v3")
        run SetField(persistent, "image_set", "nanobanana")
        assert eval (persistent.image_set == "nanobanana")

        ## Preferencia de personajes (fg): por defecto desactivados.
        run SetField(persistent, "vn_show_fg", False)
        assert eval (persistent.vn_show_fg is False)
        click "Mostrar personajes"
        assert eval (persistent.vn_show_fg is True) timeout 5.0
        click "Mostrar personajes"
        assert eval (persistent.vn_show_fg is False) timeout 5.0

        run Return()
        assert screen "main_menu"

        ## Sala de música BGM: abrir, reproducir pista, detener y volver.
        run ShowMenu("music_room")
        pause until screen "music_room"
        run Function(vn_bgm_room_play, "bgm_a0_celda_y_tramites")
        assert eval (vn_bgm_room_current == "bgm_a0_celda_y_tramites")
        run Function(vn_bgm_room_stop)
        assert eval (vn_bgm_room_current is None)
        run Return()
        assert screen "main_menu"

        ## Galería: comprobar que antes de jugar se abre correctamente.
        run ShowMenu("gallery")
        pause until screen "gallery"
        run Return()
        assert screen "main_menu"

        ## Video promocional del menú (pantalla modal y cierre).
        run Show("vn_promo_video", video_path=vn_video_path("vid_00_promo_16x9"))
        pause until screen "vn_promo_video"
        run [Stop("movie"), Hide("vn_promo_video")]
        pause until not screen "vn_promo_video"
        assert screen "main_menu"

        ## Inicio de partida: video introductorio (omisible) -> Arco 0 -> primera decisión -> avance.
        run Start()
        advance until screen "choice"
        assert eval ("a0_e1_1" in (persistent.vn_seen_scenes or ()))
        click "Escribir la lista"
        advance until "La oficina de trámites"
        assert eval (vn_nota_celda == "lista")
        assert eval ("a0_e1_2" in (persistent.vn_seen_scenes or ()))

        ## Galería tras partida real: las escenas vistas están desbloqueadas y se abre el visor.
        run ShowMenu("gallery")
        pause until screen "gallery"
        assert eval (vn_gallery_is_scene_seen("a0_e1_1"))
        assert eval (len(vn_gallery_scene_entries("a0_e1_1")) >= 2)
        run Show("vn_gallery_viewer", scene_key="a0_e1_1", arc_id="0")
        pause until screen "vn_gallery_viewer"
        run Hide("vn_gallery_viewer")
        pause until not screen "vn_gallery_viewer"
        run Return()

        ## Pantallas del menú de juego.
        run ShowMenu("history")
        pause until screen "history"
        assert "La oficina de trámites"
        run Return()

        run ShowMenu("save")
        pause until screen "save"
        run Return()

        run ShowMenu("load")
        pause until screen "load"
        run Return()

        run ShowMenu("about")
        pause until screen "about"
        run Return()

        run ShowMenu("help")
        pause until screen "help"
        run Return()

        ## Confirmación de salida.
        run Quit(confirm=True)
        pause until screen "confirm"
        click "No"

        ## Volver al inicio: menú rápido -> confirmación -> menú principal.
        click "Volver al inicio"
        pause until screen "confirm"
        click "Sí"
        pause until screen "main_menu"

        ## Historial accesible desde el menú principal (registro persistente).
        run ShowMenu("history")
        pause until screen "history"
        assert "La oficina de trámites"
        run Return()
        assert screen "main_menu"

    ## Debe ejecutarse el último: cambia el idioma activo.
    testcase language_switch:

        ## full_flow termina en partida o menú: asegurar menú principal.
        if not screen "main_menu":
            run MainMenu(confirm=False)
        assert screen "main_menu"

        ## Cambio de idioma desde Preferencias (i18n), con los botones reales.
        run ShowMenu("preferences")
        pause until screen "preferences"
        assert eval (_preferences.language is None)

        click "English"
        assert eval (_preferences.language == "english") timeout 5.0

        click "日本語"
        assert eval (_preferences.language == "japanese") timeout 5.0

        click "Español"
        assert eval (_preferences.language is None) timeout 5.0

        ## El texto del juego se traduce (menú de decisiones de Arco 0).
        run Return()
        assert screen "main_menu"
        run Start()
        advance until screen "choice"
        $ renpy.change_language("english")
        assert "Write the list" timeout 5.0
        assert "Escribir la lista" raw
        $ renpy.change_language("japanese")
        assert "リストを書く" timeout 5.0

        ## Restauración del idioma fuente.
        $ renpy.change_language(None)
        assert "Escribir la lista" timeout 5.0
