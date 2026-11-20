################################################################################
## arco_5.rpy — Enrutador centralizado del Arco 5: Guerra contra los humanos.

label arco_5(start_scene="a5_e1_1"):

    $ vn_current_arc = "5"
    $ vn_cuerpo = "vorgath"
    $ vn_voz = "kazuki"
    $ vn_aliada = "sera_demonio"
    $ vn_humanos = "en_guerra"

    if start_scene == "a5_e1_1":
        scene black with fade
        centered "{size=44}{b}Arco 5{/b}{/size}\n\n{size=26}Guerra contra los humanos{/size}"

    $ vn_next_scene = start_scene

    while vn_next_scene:

        if vn_next_scene == "a5_e1_1":
            call a5_e1_1
            $ vn_next_scene = _return if _return else "a5_e1_2"

        elif vn_next_scene == "a5_e1_2":
            call a5_e1_2
            $ vn_next_scene = _return if _return else "a5_e2_1"

        elif vn_next_scene == "a5_e1_3":
            call a5_e1_3
            $ vn_next_scene = _return if _return else "a5_e2_1"

        elif vn_next_scene == "a5_e2_1":
            call a5_e2_1
            $ vn_next_scene = _return if _return else "a5_e2_2"

        elif vn_next_scene == "a5_e2_2":
            call a5_e2_2
            $ vn_next_scene = _return if _return else "a5_e2_3"

        elif vn_next_scene == "a5_e2_3":
            call a5_e2_3
            $ vn_next_scene = _return if _return else "a5_e3_1"

        elif vn_next_scene == "a5_e2_4":
            call a5_e2_4
            $ vn_next_scene = _return if _return else "a5_e3_1"

        elif vn_next_scene == "a5_e2_5":
            call a5_e2_5
            $ vn_next_scene = _return if _return else "a5_e3_1"

        elif vn_next_scene == "a5_e3_1":
            call a5_e3_1
            $ vn_next_scene = _return if _return else "a5_e3_2"

        elif vn_next_scene == "a5_e3_2":
            call a5_e3_2
            $ vn_next_scene = _return if _return else "a5_e3_3"

        elif vn_next_scene == "a5_e3_3":
            call a5_e3_3
            $ vn_next_scene = _return if _return else "a5_e4_1"

        elif vn_next_scene == "a5_e4_1":
            call a5_e4_1
            $ vn_next_scene = _return if _return else "a5_e4_2"

        elif vn_next_scene == "a5_e4_2":
            call a5_e4_2
            $ vn_next_scene = _return if _return else "a5_e4_3"

        elif vn_next_scene == "a5_e4_3":
            call a5_e4_3
            $ vn_next_scene = _return if _return else "a5_e5_1"

        elif vn_next_scene == "a5_e5_1":
            call a5_e5_1
            $ vn_next_scene = _return if _return else "a5_e5_2"

        elif vn_next_scene == "a5_e5_2":
            call a5_e5_2
            $ vn_next_scene = _return if _return else "a5_e5_3"

        elif vn_next_scene == "a5_e5_3":
            call a5_e5_3
            $ vn_next_scene = _return if _return else "a5_e6_1"

        elif vn_next_scene == "a5_e6_1":
            call a5_e6_1
            $ vn_next_scene = _return if _return else "a5_e6_2"

        elif vn_next_scene == "a5_e6_2":
            call a5_e6_2
            $ vn_next_scene = _return if _return else "a5_e7_1"

        elif vn_next_scene == "a5_e7_1":
            call a5_e7_1
            $ vn_next_scene = _return if _return else "arco_6"

        else:
            return vn_next_scene

    return "arco_6"
