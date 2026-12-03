label a3_e1_4:

    $ vn_current_scene = "a3_e1_4"
    $ save_name = _("Arco 3 · Puerto Viento")

    scene bg a3_e1_4 with fade

    "Puerto Viento no es un puerto: es una herida. Una bahía de fondo negro rodeada de acantilados de ceniza. Los muelles son de hueso petrificado y madera de naufragio."

    "En vez de gaviotas, hay cuervos de tres ojos que se posan en las vergas y cuentan. No cuentan números. Cuentan otra cosa."

    kn "Lo primero que notas es el olor. Sal y azufre y maná, un trío que se pega en la ropa y no se va. Lo segundo que notas es que no hay un solo humano."

    kn "Hay demonios pequeños que cargan cajas, hay demonios altos que miran desde los tejados, hay algo con forma de cangrejo que recoge los aranceles en una concha."

    kn "La moneda aquí no es oro: es escama, es diente, es un coágulo de maná seco que se compra y se vende como si fuera pan."

    kn "En Puerto Viento, la Iglesia de Milis no es más que una anécdota de un país lejano. Nadie te mira y te ve un hereje. Te miran y ven una cosa que camina."

    kn "Eso es, para mí, la primera cortesía que me hacen en meses."

    "Un recaudador se me acerca. Es un demonio bajo, gris, con ojos de insecto y una tabla de conchas. Golpea la tabla con un dedo gordo."

    "Recaudador" "Tributo de desembarco. Una escama o tres dientes."

    ke "No tengo escamas ni dientes."

    "Recaudador" "Entonces pagas con trabajo. Un día en los muelles."

    ke "No tengo un día. Tengo prisa."

    "El recaudador me mira. Sus ojos de insecto no parpadean. Yo pienso en Eberardo: el cuerpo de un sacerdote de aldea, con las manos gastadas de tanto curar, con la espalda encorvada de tanto rezar."

    "Un cuerpo sin valor. Un cuerpo sin precio. Un cuerpo que, sin embargo, tiene una recompensa colgando del cuello en tres continentes."

    menu:
        "¿Cómo pagar el tributo de desembarco?"

        "Trabajar un día en los muelles":
            $ a3_tributo_metodo = "trabajar"
            "Trabajas el día entero entre cajas de sal y huesos petrificados. Aprendes el puerto, las voces, los olores."
            "Al caer la tarde oyes hablar de una mujer del puente que mata cazadores."
            return "a3_e2_1"

        "Pagar con una mentira":
            $ a3_tributo_metodo = "mentira"
            "Les dices que eres un mensajero de el Señor Vorgath. Te dejan pasar, pero tu paso queda registrado en la tabla de conchas."
            "Más tarde, junto al canal, te cruzas con una mujer solitaria sentada en el pretil del puente, con la capa rasgada de la Orden del Grifo... justo cuando el pasado te alcanza."
            return "a3_e2_2"

        "Pagar con sangre":
            $ a3_tributo_metodo = "sangre"
            "Dejas que te corten una escama de maná del brazo. Duele, y el cuerpo de Eberardo sangra luz. El recaudador lo nota."
            "Cruzas hacia el canal con el brazo ardiendo. En el puente, una mujer de la Orden del Grifo ya se enfrenta a los cazadores que siguen tu rastro."
            return "a3_e2_3"
