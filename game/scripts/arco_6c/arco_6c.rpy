################################################################################
## arco_6c.rpy — Orquestador del Arco 6c: Muerte y Paz.
##
## Final canónico de la ruta de paz.
## Continuidad: tras Arco 5 (guerra contra los humanos).

label arco_6c(start_scene="a6c_e1_1"):

    if start_scene == "a6c_e1_1":
        scene black with fade
        centered "{size=44}{b}Arco 6c — Muerte y Paz{/b}{/size}\n\n{size=26}El héroe muere, el protagonista muere, la amiga firma la paz{/size}"

    $ vn_current_arc = "6c"
    $ vn_next_scene = start_scene

    while vn_next_scene:

        if vn_next_scene == "a6c_e1_1":
            call a6c_e1_1
            $ vn_next_scene = _return if _return else "a6c_e1_2"

        elif vn_next_scene == "a6c_e1_2":
            call a6c_e1_2
            $ vn_next_scene = _return if _return else "a6c_e1_3"

        elif vn_next_scene == "a6c_e1_3":
            call a6c_e1_3
            $ vn_next_scene = _return if _return else "a6c_e1_4"

        elif vn_next_scene == "a6c_e1_4":
            call a6c_e1_4
            $ vn_next_scene = _return if _return else "a6c_e1_5"

        elif vn_next_scene == "a6c_e1_5":
            call a6c_e1_5
            $ vn_next_scene = _return if _return else "a6c_e2_1"

        elif vn_next_scene == "a6c_e2_1":
            call a6c_e2_1
            $ vn_next_scene = _return if _return else "a6c_e2_2"

        elif vn_next_scene == "a6c_e2_2":
            call a6c_e2_2
            $ vn_next_scene = _return if _return else "a6c_e2_3"

        elif vn_next_scene == "a6c_e2_3":
            call a6c_e2_3
            $ vn_next_scene = _return if _return else "a6c_e2_4"

        elif vn_next_scene == "a6c_e2_4":
            call a6c_e2_4
            $ vn_next_scene = _return if _return else "a6c_e3_1"

        elif vn_next_scene == "a6c_e3_1":
            call a6c_e3_1
            $ vn_next_scene = _return if _return else "a6c_e3_2"

        elif vn_next_scene == "a6c_e3_2":
            call a6c_e3_2
            $ vn_next_scene = _return if _return else "a6c_e4_1"

        elif vn_next_scene == "a6c_e4_1":
            call a6c_e4_1
            $ vn_next_scene = _return if _return else "a6c_e4_2"

        elif vn_next_scene == "a6c_e4_2":
            call a6c_e4_2
            $ vn_next_scene = _return if _return else "a6c_e4_3"

        elif vn_next_scene == "a6c_e4_3":
            call a6c_e4_3
            $ vn_next_scene = _return if _return else "a6c_e4_4"

        elif vn_next_scene == "a6c_e4_4":
            call a6c_e4_4
            $ vn_next_scene = _return if _return else "a6c_e4_5"

        elif vn_next_scene == "a6c_e4_5":
            call a6c_e4_5
            $ vn_next_scene = _return if _return else "a6c_e5_1"

        elif vn_next_scene == "a6c_e5_1":
            call a6c_e5_1
            $ vn_next_scene = _return if _return else "fin_historia"

        else:
            return vn_next_scene

    return "fin_historia"
