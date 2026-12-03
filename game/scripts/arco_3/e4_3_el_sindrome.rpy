label a3_e4_3:

    $ vn_current_scene = "a3_e4_3"
    $ save_name = _("Arco 3 · El síndrome")

    scene bg a3_e4_3 with fade

    "Sera se queda dormida con la espada al lado. Yo no duermo. Miro el techo de la cueva. Pienso en las dieciséis vigas. Pienso en una niña contando vigas. Pienso en el señor Fenn."

    "Pienso en mi primera vida, en las cinco niñas, en la celda, en la horca. Pienso en que yo también conté vigas. Las contaba en el techo de la celda del corredor de la muerte: treinta y dos."

    "Las conté todas las noches durante dos años. Y también les di las gracias a los que me daban de comer. A los guardias. Al capellán. Les di las gracias porque el hambre no entiende de culpa."

    show fg sera at center with dissolve

    "Por la mañana, Sera se despierta y me encuentra despierto."

    sera "No has dormido."

    ke "No.{#negacion}"

    sera "¿Piensas en tus vigas?"

    ke "¿Cómo sabes que tengo vigas?"

    sera "Todo el mundo tiene vigas. Los que no las tienen, tienen paredes. Y las paredes son peores, porque no se pueden contar."

    "Me mira un momento. Luego dice lo que no le he pedido, lo que le duele decir."

    sera "Hay un nombre para lo que me pasó. Lo leí en un libro de la Orden. Síndrome de Estocolmo. El rehén quiere a su secuestrador. Yo me reí cuando lo leí. Me reí y me quedé fría."

    sera "Porque yo no era un rehén, era una hija. Y porque el libro no decía la parte importante: que yo no quería al señor Fenn. Yo quería a mi padre."

    sera "Yo quería que mi padre me mirara como miraba a los muebles que le debían dinero. Yo quería que me dijera «hija, ven». Y no me lo dijo. Me dijo «sé agradecida». Y yo le di las gracias."

    ke "Te estás defendiendo. No te he preguntado."

    sera "Lo sé. Me defiendo sola. Llevo años haciéndolo."

    ke "{i}(pausa){/i} Yo también me defendía solo. En una celda, esperando la horca, escribía cartas que no mandaba. Al juez. A la pared. A nadie."

    ke "Las escribía para que alguien me escuchara. Nadie me escuchó. Hasta que me ejecutaron, y entonces me escuchó todo el mundo."

    sera "¿Por qué te ejecutaron?"

    "La pregunta del siglo. La pregunta que no se hace en Puerto Viento. La pregunta que cambia todo."

    menu:
        "¿Qué le cuentas a Sera?"

        "Contarle la verdad completa":
            $ vn_verdad_sera = "completa"
            return "a3_e4_4a"

        "Contarle la versión de Eberardo":
            $ vn_verdad_sera = "eberardo"
            return "a3_e4_4b"

        "No contarle nada":
            $ vn_verdad_sera = "ninguna"
            "Cambias de tema. Ella lo nota, y guarda el silencio como un tesoro mientras recogéis el campamento."
            return "a3_e5_1"
