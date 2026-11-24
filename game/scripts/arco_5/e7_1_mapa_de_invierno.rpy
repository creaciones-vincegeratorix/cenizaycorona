################################################################################
## Escena 7.1 — El mapa de invierno

label a5_e7_1:
    $ vn_current_scene = "a5_e7_1"
    $ save_name = _("Arco 5 · El mapa de invierno")
    scene bg a5_e7_1 with fade

    "{i}En el cráter, sobre una mesa de obsidiana de nueve metros, hay un mapa del mundo con fichas de hueso. El mapa está hecho a mano por un escribano ciego que lo dibujó de memoria y que por eso es más exacto que los otros.{/i}"

    "{i}Las fichas del norte son rojas: Coalición. Las del sur, negras: imperio. Las del este, grises: los que no se han decidido todavía, que son casi todas.{/i}"

    show fg kazuki_en_vorgath at left with dissolve
    show fg zarn at right with dissolve

    "{i}Zarn, el canciller, sostiene su libreta de siempre.{/i}"

    zarn "Señor. Tres cosas. Primera: Milis reúne cien mil hombres en la primavera. Segunda: Asura pide paz a escondidas y no la firmará mientras haya un héroe en el tablero."

    zarn "Tercera: hay un rumor de un ritual. Dicen que la Iglesia va a invocar algo."

    kn "Invocar algo. Anoto: las buenas noticias siempre vienen en tercero. Anoto: la tercera es la que duele. Anoto: llevo dos vidas oyendo tres cosas y siempre la tercera."

    hide fg zarn with dissolve
    show fg sera_demonio at right with dissolve

    "{i}Sera habla sin levantar la vista del mapa.{/i}"

    sera "Un héroe de otro mundo. Lo he visto antes, en una Orden que se creyó su propio cuento. Lo invocan, lo usan, lo tiran."

    kv "¿Y qué hacemos?"

    sera "O lo rompemos antes de que llegue, o lo rompemos después. No hay más."

    "{i}Y aquí el mapa se queda quieto.{/i}"

    if vn_arriesgo_sera and vn_rompio_palabra:
        "{i}Pero el invierno no concede tregua a quien gastó a su espada y quemó su palabra. Sera sigue rota desde el valle y, tras Piedra Nieve, nadie vuelve a rendirse ante el trono.{/i}"
        "{i}La Coalición cierra el valle en invierno, el imperio se desmorona y el cuerpo de Vorgath cae en la nieve de Brumalbajo sin trono.{/i}"
        hide fg sera_demonio with dissolve
        hide fg kazuki_en_vorgath with dissolve
        return "final_malo_5"

    "{i}Aquí decides qué clase de final quieres.{/i}"

    menu:
        "El punto de quiebre. ¿Qué camino toma el imperio?"

        "Ofensiva total — romper la Coalición antes de que invoquen nada":
            $ vn_ruta = "oscura"
            "{i}Romper la Coalición antes de que invoquen nada. La ruta oscura canónica hacia el trono absoluto.{/i}"
            hide fg sera_demonio with dissolve
            hide fg kazuki_en_vorgath with dissolve
            return "arco_6"

        "Negociar — aceptar la paz a escondidas de Asura y firmar con la condesa":
            $ vn_ruta = "paz"
            "{i}Aceptar la paz a escondidas de Asura y sentarse a firmar con la condesa exiliada.{/i}"
            hide fg sera_demonio with dissolve
            hide fg kazuki_en_vorgath with dissolve
            return "arco_6c"

        "Arriesgar al héroe — dejar que lo invoquen y enfrentarlo de frente":
            $ vn_ruta = "heroica"
            "{i}Dejar que lo invoquen y esperarlo en el tablero, cara a cara.{/i}"
            hide fg sera_demonio with dissolve
            hide fg kazuki_en_vorgath with dissolve
            return "arco_6b"
