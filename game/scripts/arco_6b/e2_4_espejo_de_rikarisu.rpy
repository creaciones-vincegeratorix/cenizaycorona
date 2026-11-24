################################################################################
## Escena 2.4 — El espejo de Rikarisu, noche

label a6b_e2_4:
    $ vn_current_scene = "a6b_e2_4"
    $ save_name = _("Arco 6b · El espejo de Rikarisu")
    scene bg a6b_e2_4 with fade

    "{i}Una sala sin ventanas. En el centro, un espejo de agua negra, sostenido por cuatro demonios de piedra. Veyra lo abre con una navaja: un corte en la palma, una gota.{/i}"

    "{i}El agua se aclara: el cráter de Rikarisu, el castillo de Vorgath, la corte.{/i}"

    "{i}La corte: un salón de columnas retorcidas, un trono de obsidiana, y delante del trono, una mesa larga con doce personas arrodilladas, vestidas con sayo gris. Sirven vino. No comen. No miran.{/i}"

    show fg kazuki_en_vorgath at left with dissolve

    "{i}Detrás del trono, un hombre enorme, de hombros anchos, la piel grisácea, los ojos de demonio: dos iris rojos en un mar negro. Vorgath.{/i}"

    "{i}Pero la voz no es la de un demonio: es una voz de oficina, seca, educada, con un acento que no es de ningún país.{/i}"

    kv "{i}(en el espejo, sin mirar a la cámara, sirviendo vino){/i} Que beban. Que coman. Nadie sale de mi mesa con hambre. Esa es la regla."

    show fg sera_demonio at right with dissolve

    "{i}Los esclavos beben. No hablan. Kazuki se sienta en el trono. A su lado, una mujer: Sera. Veintiocho años, el pelo suelto, los ojos de demonio, una espada larga apoyada en el hombro. No mira el espejo. Mira a Kazuki.{/i}"

    kv "{i}(al espejo, como si supiera){/i} ¿Me estás viendo, héroe? Yo también fui un oficinista. Sé contar. Llevo contados los pueblos: cuarenta y uno. Los condenados: dos mil trescientos."

    kv "Los que han pasado por mi mesa: no los cuento. Me dan asco los números redondos."

    ren "{i}(al espejo, con la voz rota){/i} ¿Por qué?"

    kv "{i}(sonriendo, con la cortesía de un anfitrión){/i} Porque puedo. Porque nadie me lo impidió. Porque el mundo es una fila y yo aprendí a colarme."

    ren "Voy a pararte."

    kv "{i}(encogiéndose de hombros){/i} Eso dicen todos. La última persona que lo dijo está en mi mesa. No habla mucho. ¿Quieres verla?"

    "{i}Mueve el espejo: una mujer arrodillada, con la boca cosida. No la mostramos. Solo vemos la mano de Sera, que se lleva a la boca, y el gesto de quien ha visto eso muchas veces.{/i}"

    sera "{i}(al fin, con la voz rota){/i} No le mires. No le escuches. Es un trámite. Los trámites no se discuten: se acaban."

    kv "{i}(riendo, sin alegría){/i} Mi querida Sera. La única persona que me dice la verdad. Por eso la conservo."

    hide fg kazuki_en_vorgath with dissolve
    hide fg sera_demonio with dissolve

    "{i}El espejo se cierra. La sala se queda a oscuras. Ren se queda de pie, con las manos en los bolsillos, tocando el reloj.{/i}"

    show fg ren at center with dissolve

    ren "{i}(bajo){/i} ¿Quién es ella?"

    veyra "La espada del monstruo. No la mires."

    ren "¿Por qué?"

    veyra "Porque te verá a ti. Y no te va a gustar lo que vea."

    "{i}Ren saca el reloj. Lo abre. Lo cierra. Lo abre. El tic-tac no se oye. Nunca se oye. Pero él lo oye.{/i}"

    menu:
        "{i}El primer golpe. La marcha empieza mañana.{/i}"

        "Liberar las aldeas de la frontera primero":
            $ vn_ren_libero_aldeas = True
            ren "Las aldeas primero."
            "{i}Liora alza la vista y sonríe por primera vez en semanas; sabe que la campaña será lenta y cara.{/i}"
            liora "¿Por qué?"
            ren "Porque si no, ¿para qué voy?"
            veyra "{i}(suspirando){/i} Esa es la respuesta que me temía."
            hide fg ren with dissolve
            return "a6b_e3_1"

        "Marchar directo al cráter":
            $ vn_ren_libero_aldeas = False
            ren "Directo al cráter. Si no paramos esto en la raíz, las aldeas volverán a caer."
            "{i}El alto mando de la Iglesia aprueba de inmediato. Liora guarda silencio y aprieta la mandíbula: las aldeas de la frontera quedan atrás, y el primer pueblo que liberen estará vacío.{/i}"
            veyra "{i}(suspirando){/i} Esa es la respuesta que esperaba. No la que me gusta."
            hide fg ren with dissolve
            return "a6b_e3_2"
