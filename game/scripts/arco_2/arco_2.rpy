################################################################################
## arco_2.rpy — Enrutador centralizado del Arco 2: Escape.
##
## Controla el flujo completo de las 35 escenas del Arco 2 (a2_e1_1 a a2_e6_4),
## sus bifurcaciones, convergencias, la salida al Final Malo 2 (Ashwick) y
## la transición canónica al Arco 3 (Viaje al continente demoníaco).

label arco_2(start_scene="a2_e1_1"):

    $ vn_current_arc = "2"
    $ vn_next_scene = start_scene

    if start_scene == "a2_e1_1":
        $ vn_cuerpo = "eberardo"
        $ vn_voz = "kazuki"
        scene black with fade
        centered "{size=44}{b}Arco 2 — Escape{/b}{/size}\n\n{size=26}El valle, Ashwick y el camino al sur{/size}"

    while vn_next_scene:

        if vn_next_scene == "a2_e1_1":
            call a2_e1_1
            $ vn_next_scene = _return or "a2_e1_2"

        elif vn_next_scene == "a2_e1_2":
            call a2_e1_2
            $ vn_next_scene = _return or "a2_e1_3"

        elif vn_next_scene == "a2_e1_3":
            call a2_e1_3
            $ vn_next_scene = _return or "a2_e1_5"

        elif vn_next_scene == "a2_e1_4":
            call a2_e1_4
            $ vn_next_scene = _return or "a2_e1_5"

        elif vn_next_scene == "a2_e1_5":
            call a2_e1_5
            $ vn_next_scene = _return or "a2_e1_6"

        elif vn_next_scene == "a2_e1_6":
            call a2_e1_6
            $ vn_next_scene = _return or "a2_e2_1"

        elif vn_next_scene == "a2_e2_1":
            call a2_e2_1
            $ vn_next_scene = _return or "a2_e2_2"

        elif vn_next_scene == "a2_e2_2":
            call a2_e2_2
            $ vn_next_scene = _return or "a2_e2_3"

        elif vn_next_scene == "a2_e2_3":
            call a2_e2_3
            $ vn_next_scene = _return or "a2_e2_4"

        elif vn_next_scene == "a2_e2_4":
            call a2_e2_4
            $ vn_next_scene = _return or "a2_e2_7"

        elif vn_next_scene == "a2_e2_5":
            call a2_e2_5
            $ vn_next_scene = _return or "a2_e2_7"

        elif vn_next_scene == "a2_e2_6":
            call a2_e2_6
            $ vn_next_scene = _return or "a2_e2_7"

        elif vn_next_scene == "a2_e2_7":
            call a2_e2_7
            $ vn_next_scene = _return or "a2_e3_1"

        elif vn_next_scene == "a2_e3_1":
            call a2_e3_1
            $ vn_next_scene = _return or "a2_e3_2"

        elif vn_next_scene == "a2_e3_2":
            call a2_e3_2
            $ vn_next_scene = _return or "a2_e3_3"

        elif vn_next_scene == "a2_e3_3":
            call a2_e3_3
            $ vn_next_scene = _return or "a2_e3_4"

        elif vn_next_scene == "a2_e3_4":
            call a2_e3_4
            $ vn_next_scene = _return or "a2_e3_7"

        elif vn_next_scene == "a2_e3_5":
            call a2_e3_5
            $ vn_next_scene = _return or "a2_e3_7"

        elif vn_next_scene == "a2_e3_6":
            call a2_e3_6
            $ vn_next_scene = _return or "a2_e3_7"

        elif vn_next_scene == "a2_e3_7":
            call a2_e3_7
            $ vn_next_scene = _return or "a2_e4_1"

        elif vn_next_scene == "a2_e4_1":
            call a2_e4_1
            $ vn_next_scene = _return or "a2_e4_2"

        elif vn_next_scene == "a2_e4_2":
            call a2_e4_2
            $ vn_next_scene = _return or "a2_e4_3"

        elif vn_next_scene == "a2_e4_3":
            call a2_e4_3
            $ vn_next_scene = _return or "a2_e4_5"

        elif vn_next_scene == "a2_e4_4":
            call a2_e4_4
            $ vn_next_scene = _return or "a2_e4_5"

        elif vn_next_scene == "a2_e4_5":
            call a2_e4_5
            $ vn_next_scene = _return or "a2_e5_1"

        elif vn_next_scene == "a2_e5_1":
            call a2_e5_1
            $ vn_next_scene = _return or "a2_e5_2"

        elif vn_next_scene == "a2_e5_2":
            call a2_e5_2
            $ vn_next_scene = _return or "a2_e5_3"

        elif vn_next_scene == "a2_e5_3":
            call a2_e5_3
            $ vn_next_scene = _return or "a2_e5_4"

        elif vn_next_scene == "a2_e5_4":
            call a2_e5_4
            $ vn_next_scene = _return or "a2_e6_1"

        elif vn_next_scene == "a2_e5_5":
            call a2_e5_5
            $ vn_next_scene = _return or "a2_e6_1"

        elif vn_next_scene == "a2_e5_6":
            call a2_e5_6
            $ vn_next_scene = _return or "a2_e6_1"

        elif vn_next_scene == "a2_e6_1":
            call a2_e6_1
            $ vn_next_scene = _return or "a2_e6_3"

        elif vn_next_scene == "a2_e6_2":
            call a2_e6_2
            $ vn_next_scene = _return or "final_malo_2"

        elif vn_next_scene == "a2_e6_3":
            call a2_e6_3
            $ vn_next_scene = _return or "a2_e6_4"

        elif vn_next_scene == "a2_e6_4":
            call a2_e6_4
            $ vn_next_scene = _return or "arco_3"

        elif vn_next_scene in ("arco_0", "arco_1", "arco_2", "arco_3", "arco_4", "arco_5", "arco_6", "arco_6b", "arco_6c", "arco_7", "final_malo_1", "final_malo_2", "final_malo_3", "final_malo_4", "final_malo_5", "final_malo_6", "fin_historia"):
            return vn_next_scene

        else:
            $ vn_next_scene = None

    return "arco_3"
