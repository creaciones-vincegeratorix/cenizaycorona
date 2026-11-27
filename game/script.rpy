################################################################################
## script.rpy — Archivo centralizado de la novela visual "Ceniza y Corona".
##
## Centraliza el estado global (flags de ruta), el punto de entrada `start` y
## el enrutamiento entre todos los arcos:
##   - Arco 0:  game/scripts/arco_0/arco_0.rpy
##   - Arco 1:  game/scripts/arco_1/arco_1.rpy
##   - Arco 2:  game/scripts/arco_2/arco_2.rpy
##   - Arco 3:  game/scripts/arco_3/arco_3.rpy
##   - Arco 4:  game/scripts/arco_4/arco_4.rpy
##   - Arco 5:  game/scripts/arco_5/arco_5.rpy
##   - Arco 6:  game/scripts/arco_6/arco_6.rpy     (Overlord)
##   - Arco 6b: game/scripts/arco_6b/arco_6b.rpy   (Héroe victoria)
##   - Arco 6c: game/scripts/arco_6c/arco_6c.rpy   (Héroe muere y paz)
##   - Arco 7:  game/scripts/arco_7/arco_7.rpy     (Finales malos)

################################################################################
## Variables de estado de la novela (persistentes en partidas y rollback).

## Flags principales de la Biblia
default vn_cuerpo = "kazuki"          # kazuki | eberardo | demonio_mayor | vorgath | muerto
default vn_voz = "kazuki"             # kazuki | eberardo | mixta
default vn_aliada = "ninguna"         # ninguna | sera | sera_demonio | sera_muerte
default vn_ruta = "oscura"            # oscura | heroica | paz
default vn_humanos = "en_guerra"      # libres | esclavizados | en_guerra
default vn_bruja = "viva"             # viva | muerta

## Decisiones específicas a lo largo de los arcos
default vn_nota_celda = "lista"           # lista | nombres | nada
default vn_rezo_celda = "no_rezar"        # rezar | no_rezar | madre
default vn_plegaria_horca = "negarse"     # rezar | negarse
default vn_confeso_mara = False
default vn_rehen_elena = False
default vn_huida_caballo = False
default vn_devoro_garm = False
default vn_trato_corvin = False
default vn_verdad_sera = "ninguna"        # completa | eberardo | ninguna
default vn_devoro_demonio = False
default vn_compartio_corazon = False
default vn_conto_cinco_vorgath = False
default vn_pacto_corte = "sera"           # devoradores | sera | viejos
default vn_trato_torrava = "trabajo"      # trabajo | sacrificio | ejemplaridad
default vn_arriesgo_sera = False
default vn_rompio_palabra = False
default vn_rendicion_piedra = "condiciones"
default vn_tregua_romelia = "no_contestar"
default vn_ultima_decision = "perdonar"
default vn_ren_acepto = True
default vn_ren_libero_aldeas = True
default vn_ren_espero_viveres = False
default vn_ren_epilogo = "volver"
default vn_sera_arma = "cuchillo"

## Navegación y seguimiento de posición actual
default vn_current_arc = "0"
default vn_current_scene = ""
default vn_next_arc = "arco_0"
default vn_next_scene = ""
default vn_final_alcanzado = ""
default vn_final_video = ""

init python:
    def reset_story_flags():
        store.vn_cuerpo = "kazuki"
        store.vn_voz = "kazuki"
        store.vn_aliada = "ninguna"
        store.vn_ruta = "oscura"
        store.vn_humanos = "en_guerra"
        store.vn_bruja = "viva"

        store.vn_nota_celda = "lista"
        store.vn_rezo_celda = "no_rezar"
        store.vn_plegaria_horca = "negarse"
        store.vn_confeso_mara = False
        store.vn_rehen_elena = False
        store.vn_huida_caballo = False
        store.vn_devoro_garm = False
        store.vn_trato_corvin = False
        store.vn_verdad_sera = "ninguna"
        store.vn_devoro_demonio = False
        store.vn_compartio_corazon = False
        store.vn_conto_cinco_vorgath = False
        store.vn_pacto_corte = "sera"
        store.vn_trato_torrava = "trabajo"
        store.vn_arriesgo_sera = False
        store.vn_rompio_palabra = False
        store.vn_rendicion_piedra = "condiciones"
        store.vn_tregua_romelia = "no_contestar"
        store.vn_ultima_decision = "perdonar"
        store.vn_ren_acepto = True
        store.vn_ren_libero_aldeas = True
        store.vn_ren_espero_viveres = False
        store.vn_ren_epilogo = "volver"
        store.vn_sera_arma = "cuchillo"

        store.vn_current_arc = "0"
        store.vn_current_scene = ""
        store.vn_next_arc = "arco_0"
        store.vn_next_scene = ""
        store.vn_final_alcanzado = ""
        store.vn_final_video = ""


################################################################################
## Punto de entrada principal y enrutador centralizado de la novela.

label start:

    scene black
    $ reset_story_flags()
    $ vn_history_reset()
    $ vn_play_cutscene("vid_00_intro")
    $ vn_next_arc = "arco_0"

    while vn_next_arc:

        if vn_next_arc == "arco_0":
            call arco_0
            $ vn_next_arc = _return

        elif vn_next_arc == "arco_1":
            call arco_1
            $ vn_next_arc = _return

        elif vn_next_arc == "arco_2":
            call arco_2
            $ vn_next_arc = _return

        elif vn_next_arc == "arco_3":
            call arco_3
            $ vn_next_arc = _return

        elif vn_next_arc == "arco_4":
            call arco_4
            $ vn_next_arc = _return

        elif vn_next_arc == "arco_5":
            call arco_5
            $ vn_next_arc = _return

        elif vn_next_arc == "arco_6":
            call arco_6
            $ vn_next_arc = _return

        elif vn_next_arc == "arco_6b":
            call arco_6b
            $ vn_next_arc = _return

        elif vn_next_arc == "arco_6c":
            call arco_6c
            $ vn_next_arc = _return

        elif vn_next_arc == "arco_7":
            call arco_7
            $ vn_next_arc = _return

        elif vn_next_arc == "final_malo_1":
            call arco_7("a7_e1_1")
            $ vn_next_arc = _return

        elif vn_next_arc == "final_malo_2":
            call arco_7("a7_e2_1")
            $ vn_next_arc = _return

        elif vn_next_arc == "final_malo_3":
            call arco_7("a7_e3_1")
            $ vn_next_arc = _return

        elif vn_next_arc == "final_malo_4":
            call arco_7("a7_e4_1")
            $ vn_next_arc = _return

        elif vn_next_arc == "final_malo_5":
            call arco_7("a7_e5_1")
            $ vn_next_arc = _return

        elif vn_next_arc == "final_malo_6":
            call arco_7("a7_e6_1")
            $ vn_next_arc = _return

        elif vn_next_arc == "fin_historia":
            $ vn_next_arc = None

        else:
            $ vn_next_arc = None

    jump fin_novela


label fin_novela:

    scene black with fade
    if vn_final_video:
        $ vn_play_cutscene(vn_final_video)
        scene black with fade
    if vn_final_alcanzado:
        centered "{size=36}{b}[vn_final_alcanzado!t]{/b}{/size}\n\n{size=24}Ceniza y Corona{/size}"
    else:
        centered "{size=36}{b}FIN{/b}{/size}\n\n{size=24}Ceniza y Corona{/size}"

    ## Volver al inicio (menú principal).
    call screen vn_fin_menu

    return
