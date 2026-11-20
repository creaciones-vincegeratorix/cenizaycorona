################################################################################
## arco_6.rpy — Enrutador centralizado del Arco 6: Overlord (final canónico oscuro).

label arco_6(start_scene="a6_e1_1"):

    $ vn_current_arc = "6"
    $ vn_cuerpo = "vorgath"
    $ vn_voz = "kazuki"
    $ vn_aliada = "sera_demonio"
    $ vn_ruta = "oscura"
    $ vn_humanos = "esclavizados"

    if start_scene == "a6_e1_1":
        scene black with fade
        centered "{size=44}{b}Arco 6 — Overlord{/b}{/size}\n\n{size=26}Final canónico oscuro{/size}\n\n{size=20}{i}Este final es una victoria. Eso es lo que lo hace feo.{/i}{/size}"

    $ vn_next_scene = start_scene

    while vn_next_scene:

        if vn_next_scene == "a6_e1_1":
            scene black with fade
            centered "{size=32}{b}Capítulo 1 — La corona{/b}{/size}"
            call a6_e1_1
            $ vn_next_scene = _return or "a6_e1_2"

        elif vn_next_scene == "a6_e1_2":
            call a6_e1_2
            $ vn_next_scene = _return or "a6_e2_1"

        elif vn_next_scene == "a6_e2_1":
            scene black with fade
            centered "{size=32}{b}Capítulo 2 — El imperio{/b}{/size}"
            call a6_e2_1
            $ vn_next_scene = _return or "a6_e2_2"

        elif vn_next_scene == "a6_e2_2":
            call a6_e2_2
            $ vn_next_scene = _return or "a6_e2_3"

        elif vn_next_scene == "a6_e2_3":
            call a6_e2_3
            $ vn_next_scene = _return or "a6_e3_1"

        elif vn_next_scene == "a6_e3_1":
            scene black with fade
            centered "{size=32}{b}Capítulo 3 — La cadena{/b}{/size}"
            call a6_e3_1
            $ vn_next_scene = _return or "a6_e3_2"

        elif vn_next_scene == "a6_e3_2":
            call a6_e3_2
            $ vn_next_scene = _return or "a6_e3_3"

        elif vn_next_scene == "a6_e3_3":
            call a6_e3_3
            $ vn_next_scene = _return or "a6_e4_1"

        elif vn_next_scene == "a6_e4_1":
            scene black with fade
            centered "{size=32}{b}Capítulo 4 — La eternidad{/b}{/size}"
            call a6_e4_1
            $ vn_next_scene = _return or "a6_e4_2"

        elif vn_next_scene == "a6_e4_2":
            call a6_e4_2
            $ vn_next_scene = _return or "a6_e4_3"

        elif vn_next_scene == "a6_e4_3":
            call a6_e4_3
            $ vn_next_scene = _return or "a6_e5_1"

        elif vn_next_scene == "a6_e5_1":
            scene black with fade
            centered "{size=32}{b}Capítulo 5 — Ceniza y corona{/b}{/size}"
            call a6_e5_1
            $ vn_next_scene = _return or "a6_e5_2"

        elif vn_next_scene == "a6_e5_2":
            call a6_e5_2
            $ vn_next_scene = _return or "a6_e5_3"

        elif vn_next_scene == "a6_e5_3":
            call a6_e5_3
            $ vn_next_scene = _return or "fin_historia"

        elif vn_next_scene in (
            "arco_0", "arco_1", "arco_2", "arco_3", "arco_4", "arco_5",
            "arco_6", "arco_6b", "arco_6c", "arco_7",
            "final_malo_1", "final_malo_2", "final_malo_3",
            "final_malo_4", "final_malo_5", "final_malo_6",
            "fin_historia",
        ):
            return vn_next_scene

        else:
            $ vn_next_scene = None

    return "fin_historia"
