################################################################################
## arco_1.rpy — Enrutador centralizado del Arco 1: "Un nuevo mundo".
##
## Contiene el bucle de despacho de las 30 escenas del Arco 1 (a1_e1_1..a1_e6_6)
## con llamadas estáticas `call` verificables por `renpy lint`.

label arco_1(start_scene="a1_e1_1"):

    $ vn_current_arc = "1"
    $ vn_cuerpo = "eberardo"
    $ vn_voz = "kazuki"

    if start_scene == "a1_e1_1":
        scene black with fade
        centered "{size=44}{b}Arco 1 — Un nuevo mundo{/b}{/size}\n\n{size=26}El traje prestado{/size}"

    $ vn_next_scene = start_scene

    while vn_next_scene:

        if vn_next_scene == "a1_e1_1":
            call a1_e1_1
            $ vn_next_scene = _return if _return is not None else "a1_e1_2"

        elif vn_next_scene == "a1_e1_2":
            call a1_e1_2
            $ vn_next_scene = _return if _return is not None else "a1_e1_3"

        elif vn_next_scene == "a1_e1_3":
            call a1_e1_3
            $ vn_next_scene = _return if _return is not None else "a1_e1_4"

        elif vn_next_scene == "a1_e1_4":
            call a1_e1_4
            $ vn_next_scene = _return if _return is not None else "a1_e2_1"

        elif vn_next_scene == "a1_e1_5":
            call a1_e1_5
            $ vn_next_scene = _return if _return is not None else "a1_e2_1"

        elif vn_next_scene == "a1_e2_1":
            call a1_e2_1
            $ vn_next_scene = _return if _return is not None else "a1_e2_2"

        elif vn_next_scene == "a1_e2_2":
            call a1_e2_2
            $ vn_next_scene = _return if _return is not None else "a1_e2_3"

        elif vn_next_scene == "a1_e2_3":
            call a1_e2_3
            $ vn_next_scene = _return if _return is not None else "a1_e2_5"

        elif vn_next_scene == "a1_e2_4":
            call a1_e2_4
            $ vn_next_scene = _return if _return is not None else "a1_e2_5"

        elif vn_next_scene == "a1_e2_5":
            call a1_e2_5
            $ vn_next_scene = _return if _return is not None else "a1_e3_1"

        elif vn_next_scene == "a1_e3_1":
            call a1_e3_1
            $ vn_next_scene = _return if _return is not None else "a1_e3_2"

        elif vn_next_scene == "a1_e3_2":
            call a1_e3_2
            $ vn_next_scene = _return if _return is not None else "a1_e3_3"

        elif vn_next_scene == "a1_e3_3":
            call a1_e3_3
            $ vn_next_scene = _return if _return is not None else "a1_e4_1"

        elif vn_next_scene == "a1_e3_4":
            call a1_e3_4
            $ vn_next_scene = _return if _return is not None else "a1_e4_1"

        elif vn_next_scene == "a1_e3_5":
            call a1_e3_5
            $ vn_next_scene = _return if _return is not None else "a1_e4_1"

        elif vn_next_scene == "a1_e4_1":
            call a1_e4_1
            $ vn_next_scene = _return if _return is not None else "a1_e4_2"

        elif vn_next_scene == "a1_e4_2":
            call a1_e4_2
            $ vn_next_scene = _return if _return is not None else "a1_e4_3"

        elif vn_next_scene == "a1_e4_3":
            call a1_e4_3
            $ vn_next_scene = _return if _return is not None else "a1_e4_4"

        elif vn_next_scene == "a1_e4_4":
            call a1_e4_4
            $ vn_next_scene = _return if _return is not None else "a1_e5_1"

        elif vn_next_scene == "a1_e4_5":
            call a1_e4_5
            $ vn_next_scene = _return if _return is not None else "a1_e5_1"

        elif vn_next_scene == "a1_e4_6":
            call a1_e4_6
            $ vn_next_scene = _return if _return is not None else "a1_e5_1"

        elif vn_next_scene == "a1_e5_1":
            call a1_e5_1
            $ vn_next_scene = _return if _return is not None else "a1_e5_2"

        elif vn_next_scene == "a1_e5_2":
            call a1_e5_2
            $ vn_next_scene = _return if _return is not None else "a1_e5_3"

        elif vn_next_scene == "a1_e5_3":
            call a1_e5_3
            $ vn_next_scene = _return if _return is not None else "a1_e6_1"

        elif vn_next_scene == "a1_e6_1":
            call a1_e6_1
            $ vn_next_scene = _return if _return is not None else "a1_e6_2"

        elif vn_next_scene == "a1_e6_2":
            call a1_e6_2
            $ vn_next_scene = _return if _return is not None else "arco_2"

        elif vn_next_scene == "a1_e6_3":
            call a1_e6_3
            $ vn_next_scene = _return if _return is not None else "arco_2"

        elif vn_next_scene == "a1_e6_4":
            call a1_e6_4
            $ vn_next_scene = _return if _return is not None else "final_malo_1"

        elif vn_next_scene == "a1_e6_5":
            call a1_e6_5
            $ vn_next_scene = _return if _return is not None else "final_malo_1"

        elif vn_next_scene == "a1_e6_6":
            call a1_e6_6
            $ vn_next_scene = _return if _return is not None else "final_malo_1"

        else:
            return vn_next_scene

    return "arco_2"
