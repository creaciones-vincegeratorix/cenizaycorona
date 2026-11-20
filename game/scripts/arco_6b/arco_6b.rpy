################################################################################
## arco_6b.rpy — Archivo centralizado del Arco 6b: La victoria del héroe.
##
## Ruta canónica heroica. Continúa el Arco 5 ("Guerra contra los humanos").
## Alterna las voces de Aya, Ren Kagami y Kazuki (en el cuerpo de Vorgath).

label arco_6b(start_scene="a6b_e1_1"):

    $ vn_current_arc = "6b"
    $ vn_ruta = "heroica"
    $ vn_next_scene = start_scene

    if start_scene == "a6b_e1_1":
        scene black with fade
        centered "{size=44}{b}Arco 6b{/b}{/size}\n\n{size=26}El héroe de otro mundo da la victoria a los humanos{/size}"

    while vn_next_scene:

        ## Capítulo 1 — La convocación
        if vn_next_scene == "a6b_e1_1":
            call a6b_e1_1
            $ vn_next_scene = _return or "a6b_e1_2"

        elif vn_next_scene == "a6b_e1_2":
            call a6b_e1_2
            $ vn_next_scene = _return or "a6b_e1_3"

        elif vn_next_scene == "a6b_e1_3":
            call a6b_e1_3
            $ vn_next_scene = _return or "a6b_e1_4"

        elif vn_next_scene == "a6b_e1_4":
            call a6b_e1_4
            $ vn_next_scene = _return or "a6b_e2_1"

        ## Capítulo 2 — El grupo
        elif vn_next_scene == "a6b_e2_1":
            call a6b_e2_1
            $ vn_next_scene = _return or "a6b_e2_2"

        elif vn_next_scene == "a6b_e2_2":
            call a6b_e2_2
            $ vn_next_scene = _return or "a6b_e2_3"

        elif vn_next_scene == "a6b_e2_3":
            call a6b_e2_3
            $ vn_next_scene = _return or "a6b_e2_4"

        elif vn_next_scene == "a6b_e2_4":
            call a6b_e2_4
            $ vn_next_scene = _return or "a6b_e3_1"

        ## Capítulo 3 — La campaña
        elif vn_next_scene == "a6b_e3_1":
            call a6b_e3_1
            $ vn_next_scene = _return or "a6b_e3_2"

        elif vn_next_scene == "a6b_e3_2":
            call a6b_e3_2
            $ vn_next_scene = _return or "a6b_e3_3"

        elif vn_next_scene == "a6b_e3_3":
            call a6b_e3_3
            $ vn_next_scene = _return or "a6b_e3_4"

        elif vn_next_scene == "a6b_e3_4":
            call a6b_e3_4
            $ vn_next_scene = _return or "a6b_e4_1"

        ## Capítulo 4 — La caída
        elif vn_next_scene == "a6b_e4_1":
            call a6b_e4_1
            $ vn_next_scene = _return or "a6b_e4_2"

        elif vn_next_scene == "a6b_e4_2":
            call a6b_e4_2
            $ vn_next_scene = _return or "a6b_e4_3"

        elif vn_next_scene == "a6b_e4_3":
            call a6b_e4_3
            $ vn_next_scene = _return or "a6b_e4_4"

        elif vn_next_scene == "a6b_e4_4":
            call a6b_e4_4
            $ vn_next_scene = _return or "a6b_e4_5"

        elif vn_next_scene == "a6b_e4_5":
            call a6b_e4_5
            $ vn_next_scene = _return or "a6b_e4_6"

        elif vn_next_scene == "a6b_e4_6":
            call a6b_e4_6
            $ vn_next_scene = _return or "a6b_e5_1"

        ## Capítulo 5 — La luz que cuesta
        elif vn_next_scene == "a6b_e5_1":
            call a6b_e5_1
            $ vn_next_scene = _return or "a6b_e5_2"

        elif vn_next_scene == "a6b_e5_2":
            call a6b_e5_2
            $ vn_next_scene = _return or "a6b_e5_3"

        elif vn_next_scene == "a6b_e5_3":
            call a6b_e5_3
            $ vn_next_scene = _return or "a6b_e5_4"

        elif vn_next_scene == "a6b_e5_4":
            call a6b_e5_4
            $ vn_next_scene = _return or "fin_historia"

        else:
            return vn_next_scene

    return "fin_historia"
