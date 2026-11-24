## Arco 1 — Capítulo 6, Escena 6.4: Final malo: La confesión (ruta de captura)

label a1_e6_4:
    $ vn_current_scene = "a1_e6_4"
    $ save_name = _("Arco 1 · Final malo: La confesión")
    scene bg a1_e6_4 with fade

    "{i}El cuerpo abre los brazos. El cuerpo confiesa. La confesión sale en la voz de Eberardo, con las palabras de Eberardo, y por un instante el cuerpo es de Eberardo otra vez, y el inquilino se queda en un rincón.{/i}"

    "{i}La confesión dice: la niña. La confesión dice: yo. La confesión dice: no sé qué me pasó. La confesión dice: la niña.{/i}"

    show fg duran at center with dissolve

    "{i}La aldea se queda quieta. Duran baja del caballo. Duran no clava la lanza. Duran coge el brazo del cuerpo con una mano de herrero, y el cuerpo se deja.{/i}"

    duran "...En nombre de la Iglesia y del Reino. Queda detenido."

    hide fg duran with dissolve

    kn "La celda es el sótano de la sacristía. Huele a incienso y a humedad. Hay una estera, una vela, un jarro de agua. El cuerpo está encadenado. El cuerpo no se resiste; el cuerpo nunca se resiste."

    kn "El cuerpo se sienta, se persigna, y la voz de Eberardo reza, y yo dejo que rece, porque rezar es lo único que el cuerpo sabe hacer sin mí."

    if vn_confeso_mara:
        "{i}Pasan los días. El vicario llega con la carta que mandó Mara. Es un hombre delgado, con una cruz de plata y unos ojos de los que miran hacia dentro.{/i}"
    else:
        "{i}Pasan los días. El vicario llega llamado por Duran. Es un hombre delgado, con una cruz de plata y unos ojos de los que miran hacia dentro.{/i}"

    "{i}El vicario pregunta. El cuerpo responde con la verdad, que es la peor de las mentiras. El vicario dice: «Esto no es posesión. Esto es otra cosa.» El vicario dice: «La niña.» El vicario dice: «¿Cuántas?» El cuerpo dice: «Cinco. Seis.» El vicario se persigna.{/i}"

    scene black with fade

    "{i}La tortura no se muestra. Hay una habitación con una mesa, una palanca, un brasero. Hay un hombre que dice «confiese» y otro que dice «diga los nombres». Hay agua fría, y después agua tibia.{/i}"

    "{i}Hay un espejo de bronce, roto, en la pared, que devuelve una cara que no es la de Eberardo ni la mía, una cara de expediente.{/i}"

    "{i}Los días pasan. El cuerpo se cura solo, con la magia negra, y los guardias lo miran y se persignan. El cuerpo no se queja. El cuerpo no tiene nada que quejar. El cuerpo solo tiene una voz, que es la mía, y una antigua, que reza.{/i}"

    "{i}El juicio: el vicario, Old Marta, Duran, el escribano. La sentencia: la hoguera, por herejía y asesinato. La Iglesia quiere fuego; el Reino quiere fuego; la aldea quiere fuego. Duran no quiere fuego, pero Duran obedece.{/i}"

    "{i}Duran, en la puerta de la celda, dice: «¿Por qué?» El cuerpo dice: «Porque el trámite se cerraba.» Duran no entiende. Duran se va.{/i}"

    "{i}La ejecución no se muestra. Hay una plaza, una pira, una multitud. Hay una corona de papel que alguien ha encontrado en la bolsa del cuerpo y que el viento se lleva. Hay una cara que mira, de lejos, con los ojos de Elena, que no llora.{/i}"

    "{i}Hay una boca que grita, de lejos, con la voz de Mara, que ya no grita: Mara no vino al juicio; Mara se había ido a dormir y no se levantó, y el médico dijo que fue el corazón, y nadie le creyó. Hay un fuego, que es un trámite más, que se enciende, que se apaga, que se archiva.{/i}"

    kn "La última cosa que oigo es la leña. La última cosa que huelo es la cera. La última cosa que veo es el cielo de Liria, que es el mismo cielo de todos los pueblos, y que no me mira."

    kn "El cuerpo se quema; el cuerpo no es mío; el cuerpo se queda en la pira, y yo me quedo con el humo. Anoto: el expediente se cierra. Anoto: el expediente no se cierra. Anoto: la ceniza sube, y en la ceniza hay una corona."

    return "final_malo_1"
