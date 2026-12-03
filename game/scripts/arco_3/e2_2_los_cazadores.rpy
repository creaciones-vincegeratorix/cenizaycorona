label a3_e2_2:

    $ vn_current_scene = "a3_e2_2"
    $ save_name = _("Arco 3 · Los cazadores")

    scene bg a3_e2_2 with fade
    show fg sera at right with dissolve

    "Aparecen por el extremo del puente. Cuatro. Llevan el polvo del camino en las botas y el acero en la mano."

    "El primero es grande, con una ballesta de repetición colgada a la espalda. El segundo es delgado, con una vara de báculo de inquisidor. Los otros dos son carne de recompensa: caras de hombre que mata por dinero."

    "Cazador grande" "Quietos los dos. No es por ella, pero ella se queda."

    sera "{i}(sin levantarse){/i} ¿Por qué?"

    "Cazador grande" "Porque el gremio paga por información y tú estás en mi información. El sacerdote de Liria desembarcó esta mañana. Tú eres la única que le ha hablado."

    ke "{i}(en voz baja, para ella){/i} No te metas."

    sera "{i}(en voz baja, para él){/i} Ya estoy metida. Tú me metiste."

    "Inquisidor" "{i}(con la voz de un hombre que ha leído demasiado){/i} El que porta el cuerpo de Eberardo de Liria es un alma condenada. La Iglesia lo reclama. El gremio lo reclama. No hay nombre para lo que eres, pero hay precio."

    ke "{i}(seco){/i} Aquí no hay Iglesia. Aquí hay un puente y un canal y un tipo que lee demasiado. La Iglesia no paga en Puerto Viento. El gremio no paga en Puerto Viento. ¿Quién os paga?"

    "Cazador grande" "Un intermediario. Un hombre de Ashwick que manda oro a los puertos. El oro no tiene bandera."

    ke "Todo el oro tiene bandera. La tuya es de mendigo con suerte."

    "El cazador grande se adelanta. La vara del inquisidor brilla con luz amarilla, la magia sagrada, la misma que el cuerpo de Eberardo usa para curar y que aquí, en este puente, sabe a herejía."

    sera "{i}(todavía sentada, con la espada apoyada en la piedra){/i} Última vez. Apartaos."

    "Cazador grande" "Mujer, no quiero problemas."

    sera "{i}(corriéndose a un lado, sin rencor){/i} Tampoco yo."

    menu:
        "¿Qué haces en el puente?"

        "Entregarse para que la dejen a ella":
            "Te adelantas para que la recompensa te separe de ella, pero ella no lo permite."
            "Su espada canta en el viento y abre paso hacia el otro lado del canal."
            return "a3_e3_1"

        "Quedarte quieto y dejar que ella resuelva":
            "Confías en la espada de la Grifo. Te quedas quieto en el pretil mientras el viento se vuelve filo."
            return "a3_e3_2"

        "Huir por el canal":
            "Abandonas a una desconocida y te lanzas por la orilla del canal. Ella te sigue, porque nadie la deja y queda con vida sin explicaciones."
            return "a3_e3_3"
