################################################################################
## arco_7.rpy — Enrutador centralizado del Arco 7: Finales Malos.
##
## Contiene seis finales malos independientes. Cada cadena concluye siempre
## retornando "fin_historia" para no caer nunca de un final malo al siguiente.

label arco_7(start_scene="a7_e1_1"):

    $ vn_current_arc = "7"

    scene black with fade

    if start_scene == "a7_e1_1":
        centered "{size=44}{b}Final Malo I{/b}{/size}\n\n{size=26}La casa que no se abre{/size}"
    elif start_scene == "a7_e2_1":
        centered "{size=44}{b}Final Malo II{/b}{/size}\n\n{size=26}La jaula de Ashwick{/size}"
    elif start_scene == "a7_e3_1":
        centered "{size=44}{b}Final Malo III{/b}{/size}\n\n{size=26}La que no llegó{/size}"
    elif start_scene == "a7_e4_1":
        centered "{size=44}{b}Final Malo IV{/b}{/size}\n\n{size=26}El cráter los mira{/size}"
    elif start_scene == "a7_e5_1":
        centered "{size=44}{b}Final Malo V{/b}{/size}\n\n{size=26}La Coalición pasa la factura{/size}"
    elif start_scene == "a7_e6_1":
        centered "{size=44}{b}Final Malo VI{/b}{/size}\n\n{size=26}Locura final{/size}"
    else:
        centered "{size=44}{b}Arco 7{/b}{/size}\n\n{size=26}Finales Malos{/size}"

    $ vn_next_scene = start_scene

    while vn_next_scene:

        ## ── Final Malo 1: La casa que no se abre ─────────────────────────────
        if vn_next_scene == "a7_e1_1":
            call a7_e1_1
            if _return is None:
                $ vn_next_scene = "a7_e1_2"
            elif _return == "fin_historia" or _return.startswith("arco_") or _return.startswith("final_malo_"):
                return _return
            else:
                $ vn_next_scene = _return

        elif vn_next_scene == "a7_e1_2":
            call a7_e1_2
            if _return is None:
                $ vn_next_scene = "a7_e1_3"
            elif _return == "fin_historia" or _return.startswith("arco_") or _return.startswith("final_malo_"):
                return _return
            else:
                $ vn_next_scene = _return

        elif vn_next_scene == "a7_e1_3":
            call a7_e1_3
            if _return is None:
                $ vn_next_scene = "a7_e1_4"
            elif _return == "fin_historia" or _return.startswith("arco_") or _return.startswith("final_malo_"):
                return _return
            else:
                $ vn_next_scene = _return

        elif vn_next_scene == "a7_e1_4":
            call a7_e1_4
            if _return is None:
                return "fin_historia"
            elif _return == "fin_historia" or _return.startswith("arco_") or _return.startswith("final_malo_"):
                return _return
            else:
                $ vn_next_scene = _return

        ## ── Final Malo 2: La jaula de Ashwick ────────────────────────────────
        elif vn_next_scene == "a7_e2_1":
            call a7_e2_1
            if _return is None:
                $ vn_next_scene = "a7_e2_2"
            elif _return == "fin_historia" or _return.startswith("arco_") or _return.startswith("final_malo_"):
                return _return
            else:
                $ vn_next_scene = _return

        elif vn_next_scene == "a7_e2_2":
            call a7_e2_2
            if _return is None:
                $ vn_next_scene = "a7_e2_3"
            elif _return == "fin_historia" or _return.startswith("arco_") or _return.startswith("final_malo_"):
                return _return
            else:
                $ vn_next_scene = _return

        elif vn_next_scene == "a7_e2_3":
            call a7_e2_3
            if _return is None:
                return "fin_historia"
            elif _return == "fin_historia" or _return.startswith("arco_") or _return.startswith("final_malo_"):
                return _return
            else:
                $ vn_next_scene = _return

        ## ── Final Malo 3: La que no llegó ────────────────────────────────────
        elif vn_next_scene == "a7_e3_1":
            call a7_e3_1
            if _return is None:
                $ vn_next_scene = "a7_e3_2"
            elif _return == "fin_historia" or _return.startswith("arco_") or _return.startswith("final_malo_"):
                return _return
            else:
                $ vn_next_scene = _return

        elif vn_next_scene == "a7_e3_2":
            call a7_e3_2
            if _return is None:
                $ vn_next_scene = "a7_e3_3"
            elif _return == "fin_historia" or _return.startswith("arco_") or _return.startswith("final_malo_"):
                return _return
            else:
                $ vn_next_scene = _return

        elif vn_next_scene == "a7_e3_3":
            call a7_e3_3
            if _return is None:
                return "fin_historia"
            elif _return == "fin_historia" or _return.startswith("arco_") or _return.startswith("final_malo_"):
                return _return
            else:
                $ vn_next_scene = _return

        ## ── Final Malo 4: El cráter los mira ─────────────────────────────────
        elif vn_next_scene == "a7_e4_1":
            call a7_e4_1
            if _return is None:
                $ vn_next_scene = "a7_e4_2"
            elif _return == "fin_historia" or _return.startswith("arco_") or _return.startswith("final_malo_"):
                return _return
            else:
                $ vn_next_scene = _return

        elif vn_next_scene == "a7_e4_2":
            call a7_e4_2
            if _return is None:
                $ vn_next_scene = "a7_e4_3"
            elif _return == "fin_historia" or _return.startswith("arco_") or _return.startswith("final_malo_"):
                return _return
            else:
                $ vn_next_scene = _return

        elif vn_next_scene == "a7_e4_3":
            call a7_e4_3
            if _return is None:
                return "fin_historia"
            elif _return == "fin_historia" or _return.startswith("arco_") or _return.startswith("final_malo_"):
                return _return
            else:
                $ vn_next_scene = _return

        ## ── Final Malo 5: La Coalición pasa la factura ───────────────────────
        elif vn_next_scene == "a7_e5_1":
            call a7_e5_1
            if _return is None:
                $ vn_next_scene = "a7_e5_2"
            elif _return == "fin_historia" or _return.startswith("arco_") or _return.startswith("final_malo_"):
                return _return
            else:
                $ vn_next_scene = _return

        elif vn_next_scene == "a7_e5_2":
            call a7_e5_2
            if _return is None:
                $ vn_next_scene = "a7_e5_3"
            elif _return == "fin_historia" or _return.startswith("arco_") or _return.startswith("final_malo_"):
                return _return
            else:
                $ vn_next_scene = _return

        elif vn_next_scene == "a7_e5_3":
            call a7_e5_3
            if _return is None:
                return "fin_historia"
            elif _return == "fin_historia" or _return.startswith("arco_") or _return.startswith("final_malo_"):
                return _return
            else:
                $ vn_next_scene = _return

        ## ── Final Malo 6: Locura final ───────────────────────────────────────
        elif vn_next_scene == "a7_e6_1":
            call a7_e6_1
            if _return is None:
                $ vn_next_scene = "a7_e6_2"
            elif _return == "fin_historia" or _return.startswith("arco_") or _return.startswith("final_malo_"):
                return _return
            else:
                $ vn_next_scene = _return

        elif vn_next_scene == "a7_e6_2":
            call a7_e6_2
            if _return is None:
                return "fin_historia"
            elif _return == "fin_historia" or _return.startswith("arco_") or _return.startswith("final_malo_"):
                return _return
            else:
                $ vn_next_scene = _return

        else:
            return "fin_historia"

    return "fin_historia"
