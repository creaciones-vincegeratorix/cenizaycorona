################################################################################
## arco_3.rpy — Enrutador centralizado del Arco 3: Viaje al Continente Demoníaco
################################################################################

default a3_cruce_metodo = "curar"        # curar | sello | jaulas
default a3_tributo_metodo = "trabajar"   # trabajar | mentira | sangre
default a3_ruta_gaslow = "kurasuma"      # kurasuma | bosque | ojo
default a3_rama_final = "separacion"     # separacion | traicion | ataque

label arco_3(start_scene="a3_e1_1"):

    $ vn_current_arc = "3"
    $ vn_next_scene = start_scene

    if start_scene == "a3_e1_1":
        $ a3_cruce_metodo = "curar"
        $ a3_tributo_metodo = "trabajar"
        $ a3_ruta_gaslow = "kurasuma"
        $ a3_rama_final = "separacion"
        scene black with fade
        centered "{size=44}{b}Arco 3{/b}{/size}\n\n{size=26}Viaje al Continente Demoníaco{/size}"

    while vn_next_scene:

        if vn_next_scene == "a3_e1_1":
            call a3_e1_1
            $ vn_next_scene = _return or "a3_e1_2"

        elif vn_next_scene == "a3_e1_2":
            call a3_e1_2
            $ vn_next_scene = _return or "a3_e1_3"

        elif vn_next_scene == "a3_e1_3":
            call a3_e1_3
            $ vn_next_scene = _return or "a3_e1_4"

        elif vn_next_scene == "a3_e1_4":
            call a3_e1_4
            $ vn_next_scene = _return or "a3_e2_1"

        elif vn_next_scene == "a3_e2_1":
            call a3_e2_1
            $ vn_next_scene = _return or "a3_e2_2"

        elif vn_next_scene == "a3_e2_2":
            call a3_e2_2
            $ vn_next_scene = _return or "a3_e3_1"

        elif vn_next_scene == "a3_e2_3":
            call a3_e2_3
            $ vn_next_scene = _return or "a3_e3_1"

        elif vn_next_scene == "a3_e3_1":
            call a3_e3_1
            $ vn_next_scene = _return or "a3_e3_2"

        elif vn_next_scene == "a3_e3_2":
            call a3_e3_2
            $ vn_next_scene = _return or "a3_e3_3"

        elif vn_next_scene == "a3_e3_3":
            call a3_e3_3
            $ vn_next_scene = _return or "a3_e4_1"

        elif vn_next_scene == "a3_e4_1":
            call a3_e4_1
            $ vn_next_scene = _return or "a3_e4_2"

        elif vn_next_scene == "a3_e4_2":
            call a3_e4_2
            $ vn_next_scene = _return or "a3_e4_3"

        elif vn_next_scene == "a3_e4_3":
            call a3_e4_3
            $ vn_next_scene = _return or "a3_e5_1"

        elif vn_next_scene == "a3_e4_4a":
            call a3_e4_4a
            $ vn_next_scene = _return or "a3_e5_1"

        elif vn_next_scene == "a3_e4_4b":
            call a3_e4_4b
            $ vn_next_scene = _return or "a3_e5_1"

        elif vn_next_scene == "a3_e5_1":
            call a3_e5_1
            $ vn_next_scene = _return or "a3_e5_2"

        elif vn_next_scene == "a3_e5_2":
            call a3_e5_2
            $ vn_next_scene = _return or "a3_e5_3"

        elif vn_next_scene == "a3_e5_3":
            call a3_e5_3
            $ vn_next_scene = _return or "a3_e5_4a"

        elif vn_next_scene == "a3_e5_4a":
            call a3_e5_4a
            $ vn_next_scene = _return or "a3_e6_1"

        elif vn_next_scene == "a3_e5_4b":
            call a3_e5_4b
            $ vn_next_scene = _return or "a3_e6_1"

        elif vn_next_scene == "a3_e5_4c":
            call a3_e5_4c
            $ vn_next_scene = _return or "a3_e6_1"

        elif vn_next_scene == "a3_e6_1":
            call a3_e6_1
            $ vn_next_scene = _return or "a3_e6_2"

        elif vn_next_scene == "a3_e6_2":
            call a3_e6_2
            $ vn_next_scene = _return or "a3_e6_3"

        elif vn_next_scene == "a3_e6_3":
            call a3_e6_3
            $ vn_next_scene = _return or "a3_e7_1"

        elif vn_next_scene == "a3_e6_4a":
            call a3_e6_4a
            $ vn_next_scene = _return or "a3_e7_1"

        elif vn_next_scene == "a3_e6_4b":
            call a3_e6_4b
            $ vn_next_scene = _return or "a3_e7_1"

        elif vn_next_scene == "a3_e7_1":
            call a3_e7_1
            $ vn_next_scene = _return or "a3_e7_2"

        elif vn_next_scene == "a3_e7_2":
            call a3_e7_2
            $ vn_next_scene = _return or "a3_e7_5"

        elif vn_next_scene == "a3_e7_3":
            call a3_e7_3
            $ vn_next_scene = _return or "a3_e7_4"

        elif vn_next_scene == "a3_e7_4":
            call a3_e7_4
            $ vn_next_scene = _return or "final_malo_3"

        elif vn_next_scene == "a3_e7_5":
            call a3_e7_5
            $ vn_next_scene = _return or "arco_4"

        elif vn_next_scene in ("arco_4", "final_malo_3", "fin_historia"):
            return vn_next_scene

        else:
            return vn_next_scene

    return "arco_4"
