################################################################################
## test_smoke.rpy — Prueba automatizada headless (smoke test).
##
## Ejecutar con: ./build.sh --target desktop --test
## o directamente: renpy.sh <proyecto> test smoke

testsuite smoke:

    setup:
        $ _test.timeout = 30.0
        skip until screen "main_menu"

    teardown:
        exit

    testcase full_flow:

        assert screen "main_menu"

        ## Juego completo: menú → diálogo → elección → final → menú.
        run Start()
        advance until screen "choice"
        click "Explorar el estudio"
        advance until "FIN de la demo"

        ## Un avance más: `label start` hace return y vuelve al menú principal.
        advance until screen "main_menu"
        assert screen "main_menu"

        ## Pantallas del menú de juego.
        run ShowMenu("preferences")
        pause until screen "preferences"
        run Return()

        run ShowMenu("load")
        pause until screen "load"
        run Return()

        run ShowMenu("history")
        pause until screen "history"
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
