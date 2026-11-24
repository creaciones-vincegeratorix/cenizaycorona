label a4_e6_2:
    $ vn_current_scene = "a4_e6_2"
    $ save_name = _("Arco 4 · El sitio donde caben dos almas")
    scene bg a4_e6_2 with fade

    "{i}El ritual tiene tres partes y las tres son ridículas: hay que nombrar al muerto, hay que nombrarse, y hay que querer ir.{/i}"

    show fg eberardo_poseido at center with dissolve

    "{i}De rodillas, con la boca negra, pronuncio la primera parte.{/i}"

    ke "Vorgath. Señor de Rikarisu. Cuatro cuerpos. Padre de uno de ellos."

    "{i}El cuerpo de Vorgath tiembla. El cuerpo de Vorgath está caliente por dentro y frío por fuera, como una casa con la chimenea encendida y las ventanas abiertas.{/i}"

    ke "Kazuki Tōdō. Veintisiete años. Archivador. Condenado por cinco. Ejecutado."

    "{i}Y ahora la tercera parte. Y la tercera parte es la más difícil porque consiste en querer ir, y uno no quiere ir a un cuerpo que huele a ceniza y que tiene quinientos años y que ha matado a su propio hijo.{/i}"

    "{i}Uno quiere ir a una casa con una higuera. Uno quiere ir a una mesa con pan. Uno quiere ir a donde haya una niña con una corona de papel, y aquí es donde la voz de Eberardo, que llevaba un año entero callada, se levanta una última vez, con una rabia de sacerdote, y dice:{/i}"

    eb_int "¡NO!"

    if not vn_a4_devoro_vorgath or not vn_devoro_demonio:
        "{i}Sin haber devorado antes, el hambre no basta para cerrar la puerta detrás de ti. La voz de Eberardo no se rompe: se enreda con la tuya en el umbral entre dos cuerpos.{/i}"
        "{i}Las dos almas caen a la vez en un recipiente que no se vacía y empiezan a devorarse una a otra dentro de un cuerpo que ya no es de nadie.{/i}"
        hide fg eberardo_poseido with dissolve
        scene black with fade
        return "final_malo_6"

    "{i}Y Kazuki, sonriendo, con la boca negra, contesta en voz alta:{/i}"

    ke "Sí."

    hide fg eberardo_poseido with dissolve

    "{i}La luz del cráter se apaga un segundo.{/i}"

    scene black with fade

    return "a4_e6_3"
