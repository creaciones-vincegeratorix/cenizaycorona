label a3_e1_2:

    $ vn_current_scene = "a3_e1_2"
    $ save_name = _("Arco 3 · El mercante de las jaulas")

    scene bg a3_e1_2 with fade

    "El puerto de Zanto tiene tres muelles: el del templo, el de la aduana y el de las jaulas. El muelle de las jaulas no está en los mapas."

    "Va a Kurasuma una vez al mes, con seda, con sal, con esclavos que caben en cajas de vino."

    "El capitán se llama Brusco, y tiene la cara curtida como una bolsa de agua de mar. En la taberna del Alquitrán, me ofrece un trato con los ojos de un hombre que ya ha decidido mi precio."

    brusco "Sacerdote. No me miento a mí mismo: te reconozco. El de Liria. La recompensa la paga el gremio y la paga la Iglesia, y entre los dos suman lo que yo gano en dos años de mareas."

    ke "Entonces ya hiciste la cuenta. ¿Por qué sigues hablando?"

    brusco "Porque la cuenta tiene una resta. El Continente Demoníaco está lleno de demonios que te comen el hígado. Los demonios no leen carteles de «se busca»."

    brusco "Tú quieres ir allá. Yo quiero ir allá. El pasaje cuesta lo mismo si te entrego vivo o si te llevo muerto, y muerto pesa menos."

    ke "¿Y si te pagara más que la recompensa?"

    brusco "¿Con qué? ¿Con el rosario?"

    ke "Con la mano. El cuerpo de Eberardo cura. Magia sagrada. La Iglesia la vende en frascos a las viudas; yo la doy en bruto, sin el frasco y sin el sermón."

    show fg eberardo_poseido at center with dissolve

    "Brusco se ríe. Le enseño la palma de la mano. Cierro los ojos y dejo que el cuerpo haga lo que el cuerpo sabe: la luz tibia, el rezo corto, la carne que se recompone."

    "El cuerpo de Eberardo cura mejor cuando yo no estoy mirando. La voz de él, en cambio, se rebulle y grita. Le echo un trago de aguardiente mental y la acallo."

    hide fg eberardo_poseido with dissolve

    ke "Tu hijo, el del ron. Tiene la tos de sangre. La curación de una noche no te la da ningún médico de Zanto. Te la doy yo por el pasaje."

    brusco "{i}(larga pausa, el silencio de un hombre que pesa){/i} El niño no tiene tos de sangre. Tiene sarampión. Lo vi ayer."

    ke "{i}(sin inmutarme){/i} El sarampión, entonces. Te cobro la mitad."

    brusco "Eres un sacerdote de mierda."

    ke "Fui muchas cosas. Ahora soy un pasajero."

    menu:
        "¿Cómo conseguir el cruce?"

        "Curar al niño de Brusco":
            $ a3_cruce_metodo = "curar"
            "El cuerpo de Eberardo gasta su magia. La voz de él se fortalece un instante y el rezo no calla en dos días."
            "A cambio, Brusco cumple su parte: pasaje en cubierta, con techo."
            return "a3_e1_3"

        "Robar el sello de libre tránsito en la aduana":
            $ a3_cruce_metodo = "sello"
            "Un trámite limpio, de oficina, de noche, con la guardia dormida."
            "Con el sello robado consigues pasaje en bodega, entre las jaulas de esclavos."
            return "a3_e1_3"

        "Esconderse entre las jaulas":
            $ a3_cruce_metodo = "jaulas"
            "Gratis, silencioso, con el riesgo de que Brusco te encuentre y te arroje por la borda como lastre."
            "Aun así, te deslizas entre la madera húmeda antes de que suelten amarras."
            return "a3_e1_3"
