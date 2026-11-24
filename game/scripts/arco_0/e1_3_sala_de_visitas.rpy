################################################################################
## Escena 1.3 — Sala de visitas, 2:15 p. m.

label a0_e1_3:
    $ vn_current_scene = "a0_e1_3"
    $ save_name = _("Arco 0 · Sala de visitas")
    scene bg a0_e1_3 with fade

    "{i}Sala de visitas. 2:15 p. m.{/i}"

    "{i}Una mesa entre dos. Un cristal. Un teléfono de plástico. Al otro lado, el abogado, Harada, cincuenta años, con la corbata floja y una carpeta gastada.{/i}"

    "{i}Lleva toda la causa. Conoce la cifra. La mira de frente, que es la única forma de mirarla.{/i}"

    show fg kazuki_moderno at center with dissolve

    harada "He traído el escrito de indulto. Lo he presentado esta mañana."

    k "Lo van a rechazar."

    harada "Probablemente. Pero hay que presentarlo. Es un trámite."

    k "Sí. Es un trámite."

    "{i}Harada abre la carpeta.{/i}"

    harada "Quería enseñarte algo. No debería. Pero quiero que lo veas."

    "{i}Saca una hoja. Una fotografía. La mira antes de enseñármela, y en su cara pasa algo, una cosa que se rompe y se recompone, y entonces me la da.{/i}"

    "{i}La miro. Es una imagen de la sala del juicio. No se ve a nadie. Solo se ve una fila de sillas vacías, y en una de ellas, un bolso pequeño, rosa, con una cremallera, y al lado, en el suelo, unas bolas de pelo.{/i}"

    "{i}Es una imagen tonta. Es una imagen que no debería estar en un expediente. Es una imagen que el juez admitió porque era relevante, y es relevante, claro que lo es, es lo más relevante que hay, es lo único relevante.{/i}"

    "{i}Y sin embargo nadie la mira dos veces, nadie puede mirarla dos veces, y yo la estoy mirando dos veces, y ya no voy a poder dejar de mirarla, y eso es lo que me pasa, que el papel te deja mirar lo que no deberías.{/i}"

    harada "No deberías haberla visto."

    k "Ya la he visto."

    harada "La retiro del expediente. No va a servir de nada, pero la retiro."

    k "No. Déjela. Que quede. Que quede constancia."

    "{i}Silencio. Harada se pasa una mano por la cara. Es un hombre que ha hecho su trabajo, que ha presentado los escritos, que ha pedido los plazos, que ha citado los artículos, que ha hecho todo lo que la ley permite.{/i}"

    "{i}Y que sin embargo sabe que la ley no sirve, que la ley es un traje que no le queda bien a esto, que la ley dice violación y asesinato y lo dice con la boca pequeña, con la tinta azul del sello, con la casilla correcta.{/i}"

    "{i}Y que las palabras no entran, no caben, son demasiado pequeñas para lo que hay que nombrar, y sin embargo no hay más palabras, y eso es lo terrible: que no hay más palabras, que el idioma se quedó corto, que la ley se quedó corta, que todos nos quedamos cortos.{/i}"

    harada "Tu hermano ha venido. Está fuera. No ha querido entrar. Dice que no puede."

    "{i}Un largo silencio.{/i}"

    k "Está bien. Que no entre. Que se quede fuera. Que no me vea así."

    harada "¿Quieres que le diga algo?"

    k "Que no me espere. Que mañana no venga. Que no recoja nada. Que lo queme todo. Que no guarde nada. Que no quiera saber nada."

    "{i}Harada apunta.{/i}"

    harada "¿Y eso es todo?{#harada}"

    "{i}Kazuki mira el cristal, la sala, el pasillo que se ve más allá.{/i}"

    k "¿Sabe qué es lo que más me molesta? Que mi hermano tiene dos hijas. Que va a volver a casa y las va a mirar. Y que no las va a poder mirar igual."

    k "Y que esa mirada, la nueva, la que va a tener a partir de mañana, me la voy a haber llevado yo, a él se la voy a haber dejado, porque eso es lo que hago: dejo cosas, dejo miradas, dejo un rastro de miradas a mi espalda, y no hay trámite que lo limpie."

    "{i}Harada no dice nada. Guarda la carpeta. Se levanta. Al llegar a la puerta, se vuelve.{/i}"

    harada "¿Quieres que un sacerdote...?"

    k "No. No quiero un sacerdote. No quiero a nadie que me perdone."

    k "No me van a perdonar, y con razón, y si me perdonaran, sería peor, porque significaría que esto se puede perdonar, y no se puede, no se puede, no se puede."

    "{i}Harada se va. La sala de visitas se queda vacía. La mirada sube, despacio, hasta el techo, donde hay un ventanuco pequeño, cuadrado, con el cielo de noviembre, gris, sin nubes, sin forma, solo gris.{/i}"

    "{i}El gris de siempre, el gris de las oficinas, el gris de las colas, el gris de los trámites, y ese gris es lo que más se parece a la misericordia, porque no dice nada, no promete nada, no exige nada.{/i}"

    menu:
        "{i}Antes de dormir.{/i}"

        "Rezar":
            $ vn_rezo_celda = "rezar"
            "{i}No hay oración, pero la boca la dice. Una oración de oficinista, de casillas y plazos. Nadie la oye.{/i}"

        "No rezar":
            $ vn_rezo_celda = "no_rezar"
            "{i}Se queda mirando el techo. El techo no dice nada. Es un trámite limpio.{/i}"

        "Llamar a la madre":
            $ vn_rezo_celda = "madre"
            "{i}El teléfono suena. Nadie coge. La madre no coge. Nunca cogió.{/i}"

    hide fg kazuki_moderno with dissolve

    return
