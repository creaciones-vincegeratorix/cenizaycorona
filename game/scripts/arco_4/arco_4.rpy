################################################################################
## arco_4.rpy — Controlador centralizado del Arco 4: Logro ser el Señor Demonio.
##
## Enruta las 23 escenas del Arco 4 (a4_e1_1 a a4_e7_3) mediante llamadas
## estáticas verificables por `renpy lint` y devuelve el siguiente arco o
## final malo a `game/script.rpy`.

## Variables auxiliares internas del Arco 4
default vn_a4_noche_juntos = True
default vn_a4_entrada_corte = "comprar"
default vn_a4_devoro_vorgath = True

label arco_4(start_scene="a4_e1_1"):

    $ vn_current_arc = "4"
    $ vn_next_scene = start_scene

    if start_scene == "a4_e1_1":
        $ vn_a4_noche_juntos = True
        $ vn_a4_entrada_corte = "comprar"
        $ vn_a4_devoro_vorgath = True
        scene black with fade
        centered "{size=44}{b}Arco 4{/b}{/size}\n\n{size=26}Logro ser el Señor Demonio{/size}"

    while vn_next_scene:

        if vn_next_scene == "a4_e1_1":
            call a4_e1_1
            $ vn_next_scene = _return if _return is not None else "a4_e1_2"

        elif vn_next_scene == "a4_e1_2":
            call a4_e1_2
            $ vn_next_scene = _return if _return is not None else "a4_e1_3"

        elif vn_next_scene == "a4_e1_3":
            call a4_e1_3
            $ vn_next_scene = _return if _return is not None else "a4_e1_5"

        elif vn_next_scene == "a4_e1_4":
            call a4_e1_4
            $ vn_next_scene = _return if _return is not None else "a4_e1_5"

        elif vn_next_scene == "a4_e1_5":
            call a4_e1_5
            $ vn_next_scene = _return if _return is not None else "a4_e1_6"

        elif vn_next_scene == "a4_e1_6":
            call a4_e1_6
            $ vn_next_scene = _return if _return is not None else "a4_e2_1"

        elif vn_next_scene == "a4_e2_1":
            call a4_e2_1
            $ vn_next_scene = _return if _return is not None else "a4_e2_2"

        elif vn_next_scene == "a4_e2_2":
            call a4_e2_2
            $ vn_next_scene = _return if _return is not None else "a4_e2_3"

        elif vn_next_scene == "a4_e2_3":
            call a4_e2_3
            $ vn_next_scene = _return if _return is not None else "a4_e3_1"

        elif vn_next_scene == "a4_e3_1":
            call a4_e3_1
            $ vn_next_scene = _return if _return is not None else "a4_e3_2"

        elif vn_next_scene == "a4_e3_2":
            call a4_e3_2
            $ vn_next_scene = _return if _return is not None else "a4_e3_3"

        elif vn_next_scene == "a4_e3_3":
            call a4_e3_3
            $ vn_next_scene = _return if _return is not None else "a4_e4_1"

        elif vn_next_scene == "a4_e4_1":
            call a4_e4_1
            $ vn_next_scene = _return if _return is not None else "a4_e4_2"

        elif vn_next_scene == "a4_e4_2":
            call a4_e4_2
            $ vn_next_scene = _return if _return is not None else "a4_e4_3"

        elif vn_next_scene == "a4_e4_3":
            call a4_e4_3
            $ vn_next_scene = _return if _return is not None else "a4_e5_1"

        elif vn_next_scene == "a4_e5_1":
            call a4_e5_1
            $ vn_next_scene = _return if _return is not None else "a4_e5_2"

        elif vn_next_scene == "a4_e5_2":
            call a4_e5_2
            $ vn_next_scene = _return if _return is not None else "a4_e6_1"

        elif vn_next_scene == "a4_e6_1":
            call a4_e6_1
            $ vn_next_scene = _return if _return is not None else "a4_e6_2"

        elif vn_next_scene == "a4_e6_2":
            call a4_e6_2
            $ vn_next_scene = _return if _return is not None else "a4_e6_3"

        elif vn_next_scene == "a4_e6_3":
            call a4_e6_3
            $ vn_next_scene = _return if _return is not None else "a4_e7_1"

        elif vn_next_scene == "a4_e7_1":
            call a4_e7_1
            $ vn_next_scene = _return if _return is not None else "a4_e7_2"

        elif vn_next_scene == "a4_e7_2":
            call a4_e7_2
            $ vn_next_scene = _return if _return is not None else "a4_e7_3"

        elif vn_next_scene == "a4_e7_3":
            call a4_e7_3
            $ vn_next_scene = _return if _return is not None else "arco_5"

        else:
            return vn_next_scene

    return "arco_5"
