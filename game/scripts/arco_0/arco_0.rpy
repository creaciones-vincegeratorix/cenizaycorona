################################################################################
## arco_0.rpy — Archivo centralizado del Arco 0: Introducción / Prólogo.
##
## Orquesta las 12 escenas del Arco 0 (Capítulos 1 a 4) y enruta al Arco 1.

label arco_0(start_scene="a0_e1_1"):

    $ vn_current_arc = "0"
    $ vn_next_scene = start_scene

    if start_scene == "a0_e1_1":
        scene black with fade
        centered "{size=44}{b}Arco 0 — Prólogo{/b}{/size}\n\n{size=26}Capítulo 1 · Las últimas notas de mi vida{/size}"

    while vn_next_scene:

        if vn_next_scene == "a0_e1_1":
            call a0_e1_1
            $ vn_next_scene = _return if _return is not None else "a0_e1_2"

        elif vn_next_scene == "a0_e1_2":
            call a0_e1_2
            $ vn_next_scene = _return if _return is not None else "a0_e1_3"

        elif vn_next_scene == "a0_e1_3":
            call a0_e1_3
            $ vn_next_scene = _return if _return is not None else "a0_e1_4"

        elif vn_next_scene == "a0_e1_4":
            call a0_e1_4
            $ vn_next_scene = _return if _return is not None else "a0_e2_1"

        elif vn_next_scene == "a0_e2_1":
            scene black with fade
            centered "{size=36}{b}Capítulo 2{/b}{/size}\n\n{size=26}El viajero{/size}"
            call a0_e2_1
            $ vn_next_scene = _return if _return is not None else "a0_e2_2"

        elif vn_next_scene == "a0_e2_2":
            call a0_e2_2
            $ vn_next_scene = _return if _return is not None else "a0_e2_3"

        elif vn_next_scene == "a0_e2_3":
            call a0_e2_3
            $ vn_next_scene = _return if _return is not None else "a0_e2_4"

        elif vn_next_scene == "a0_e2_4":
            call a0_e2_4
            $ vn_next_scene = _return if _return is not None else "a0_e3_1"

        elif vn_next_scene == "a0_e3_1":
            scene black with fade
            centered "{size=36}{b}Capítulo 3{/b}{/size}\n\n{size=26}La horca{/size}"
            call a0_e3_1
            $ vn_next_scene = _return if _return is not None else "a0_e3_2"

        elif vn_next_scene == "a0_e3_2":
            call a0_e3_2
            $ vn_next_scene = _return if _return is not None else "a0_e3_3"

        elif vn_next_scene == "a0_e3_3":
            call a0_e3_3
            $ vn_next_scene = _return if _return is not None else "a0_e4_1"

        elif vn_next_scene == "a0_e4_1":
            scene black with fade
            centered "{size=36}{b}Capítulo 4{/b}{/size}\n\n{size=26}El umbral{/size}"
            call a0_e4_1
            $ vn_next_scene = _return if _return is not None else "arco_1"

        else:
            return vn_next_scene

    return "arco_1"
