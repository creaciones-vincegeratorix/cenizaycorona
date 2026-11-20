################################################################################
## test_smoke.rpy — Prueba automatizada headless (smoke test) de Ceniza y Corona.
##
## Ejecutar con: ./build.sh --target desktop --test
## o directamente: renpy.sh <proyecto> test smoke

testsuite smoke:

    setup:
        $ _test.timeout = 25.0
        skip until screen "main_menu"

    teardown:
        exit

    testcase full_flow:

        assert screen "main_menu"

        ## Preferencias: comprobar selector de conjunto de imágenes (Qwen / MiniMax).
        run ShowMenu("preferences")
        pause until screen "preferences"
        run SetField(persistent, "image_set", "minimax")
        assert eval (persistent.image_set == "minimax")
        run SetField(persistent, "image_set", "qwen")
        assert eval (persistent.image_set == "qwen")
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
