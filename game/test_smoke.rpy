################################################################################
## test_smoke.rpy — Prueba automatizada headless (smoke test) de Ceniza y Corona.
##
## Ejecutar con: ./build.sh --target desktop --test
## o directamente: renpy.sh <proyecto> test smoke

testsuite smoke:

    setup:
        $ _test.timeout = 25.0
        $ renpy.change_language(None)
        ## El selector de idioma del primer arranque (o el menú si ya eligió).
        skip until screen "language_select" or screen "main_menu"
        if screen "language_select":
            click "Español"
        skip until screen "main_menu"

    teardown:
        exit

    testcase full_flow:

        assert screen "main_menu"

        ## Preferencias: comprobar selector de conjunto de imágenes
        ## (qwen-v1/v2/v3, minimax, nanobanana).
        run ShowMenu("preferences")
        pause until screen "preferences"
        run SetField(persistent, "image_set", "nanobanana")
        assert eval (persistent.image_set == "nanobanana")
        run SetField(persistent, "image_set", "qwen-v3")
        assert eval (persistent.image_set == "qwen-v3")
        run SetField(persistent, "image_set", "qwen-v1")
        assert eval (persistent.image_set == "qwen-v1")

        ## Preferencia de personajes (fg): por defecto desactivados.
        run SetField(persistent, "vn_show_fg", False)
        assert eval (persistent.vn_show_fg is False)
        click "Mostrar personajes"
        assert eval (persistent.vn_show_fg is True) timeout 5.0
        click "Mostrar personajes"
        assert eval (persistent.vn_show_fg is False) timeout 5.0

        run Return()

        assert screen "main_menu"

        ## Inicio de partida: Arco 0 -> primera decisión -> avance de escena.
        run Start()
        advance until screen "choice"
        click "Escribir la lista"
        advance until "La oficina de trámites"
        assert eval (vn_nota_celda == "lista")

        ## Pantallas del menú de juego.
        run ShowMenu("history")
        pause until screen "history"
        ## El historial recoge el diálogo ya mostrado.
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

        ## full_flow termina en partida: volver al menú principal.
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
