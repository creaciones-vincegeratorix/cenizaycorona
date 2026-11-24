## Arco 1 — Capítulo 3, Escena 3.4: La confesión a Mara

label a1_e3_4:
    $ vn_current_scene = "a1_e3_4"
    $ save_name = _("Arco 1 · La confesión a Mara")
    $ vn_confeso_mara = True
    scene bg a1_e3_4 with fade

    "{i}El cuerpo se sienta en la cama. La boca abre una confesión a medias: que no recuerda bien el camino, que ha tenido sueños, que se siente raro, como si llevara otra piel. Mara se despierta.{/i}"

    show fg mara at center with dissolve

    mara "¿Qué dices?"

    ke "Me siento raro. Como si no fuera yo. Mara, escúchame: hay cosas que no recuerdo."

    mara "...¿Una embestida? ¿Un golpe en la cabeza? Eberardo, eso es de locos. Eso es de posesión. Tengo que mandar a por el médico, o a por el vicario."

    ke "No. No es nada. Ha sido el cansancio. Perdona."

    mara "...Eberardo. No me mientas."

    kn "Mara se incorpora. Mara tiene los ojos de las que han perdido una vez y no piensan perder otra. Mara coge la mano del cuerpo y la aprieta, y yo noto la mano de Mara, que está fría."

    kn "Y noto que el cuerpo le devuelve el apretón con una fuerza que no le pido, una fuerza de hombre de cuarenta años que no sabe que la está asustando."

    kn "Mara suelta la mano. Mara dice: «Mañana mando a por el vicario.» Mara se da la vuelta. Mara se duerme, o finge dormirse."

    hide fg mara with dissolve

    "{i}A la mañana, un muchacho del pueblo cabalga hacia la capital del valle, con una carta para el vicario. La carta no dice la verdad; dice que el padre Eberardo ha enfermado del cerebro y hay que visitarlo.{/i}"

    "{i}Es suficiente. La carta es un trámite que se ha puesto en marcha y que no puedo parar, porque el cuerpo no sabe escribir la verdad y yo no sé escribir la mentira de Eberardo.{/i}"

    "{i}Esa noche, el cuerpo se levanta para beber agua. Pasa por el cuarto de los niños. La puerta está abierta. Luz duerme con la corona de papel en la mesilla. Elena duerme con el cuchillo debajo de la almohada, y los ojos, bajo los párpados, se mueven.{/i}"

    kn "Anoto: la carta es un hilo que se ha soltado. Anoto: el hilo se vuelve un lazo. Anoto: el viejo expediente se abre solo. Anoto: no he decidido nada; el cuerpo ha decidido por mí."

    kn "Anoto: el cuerpo quiere a la niña. Anoto: el cuerpo es mío. Anoto: la niña es de Eberardo. Anoto: el cuerpo no sabe de quién es la niña; el cuerpo solo sabe que hay una niña."

    return "a1_e4_1"
