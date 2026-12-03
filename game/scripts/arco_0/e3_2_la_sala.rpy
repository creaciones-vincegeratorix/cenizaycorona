################################################################################
## Escena 3.2 — La sala, 8:00 a. m.

label a0_e3_2:
    $ vn_current_scene = "a0_e3_2"
    $ save_name = _("Arco 0 · La sala")
    scene bg a0_e3_2 with fade

    "{i}La sala. 8:00 a. m.{/i}"

    "{i}Una habitación cuadrada, blanca, con una tarima elevada y tres escalones. Una soga gruesa cuelga de una viga. Hay una esterilla debajo. Las paredes son lisas, sin ventanas. En una esquina, un altar pequeño, con una campana de bronce.{/i}"

    "{i}Hay cuatro personas: el director del centro, un sacerdote laico, un médico, un escribano. Todos de uniforme, todos con una carpeta. La luz es dura, sin piedad. Todo permanece quieto, como un expediente que se abre.{/i}"

    show fg kazuki_moderno at center with dissolve

    "Director" "Tōdō Kazuki. Acérquese."

    "{i}Camino. Los escalones son tres. Los cuento: uno, dos, tres. La tarima es de madera, pintada de blanco, y cruje.{/i}"

    "{i}La soga está anudada con un nudo grueso, limpio, hecho por manos que lo han hecho muchas veces. La miro. Es una cosa sencilla. Es una cuerda. Es un trámite hecho cuerda.{/i}"

    k "¿Puedo...?"

    "Director" "¿Sí?"

    k "Quiero tocarla."

    "{i}Silencio. Los cuatro se miran. El médico asiente, despacio, como si me estuviera dando permiso para un trámite más.{/i}"

    "{i}Me acerco. Toco la cuerda. Es áspera, fría, de cáñamo, y huele a polvo y a aceite, y está gruesa, más gruesa de lo que parece.{/i}"

    "{i}Pienso que esta cuerda ha colgado de otros, que esta cuerda ha hecho su trabajo, que esta cuerda no tiene culpa, que la culpa no está en la cuerda, que la culpa está en la cifra, en los cinco, en mí.{/i}"

    k "Gracias.{#formal}"

    "Sacerdote laico" "¿Quiere rezar?"

    menu:
        "{i}La última plegaria.{/i}"

        "Rezar con él":
            $ vn_plegaria_horca = "rezar"
            "{i}Repite las palabras, sin creerlas. Las palabras son un trámite.{/i}"

        "Negarse":
            $ vn_plegaria_horca = "negarse"
            "{i}Se queda callado. El sacerdote reza solo. Nadie lo mira.{/i}"

    "{i}El sacerdote laico recita, monótono, como un texto que ha recitado mil veces: una letanía de consuelo, de perdón, de descanso eterno, y cada palabra cae en la sala como una hoja, como un papel, y yo las dejo caer, las recojo, las firmo por dentro.{/i}"

    kn "No creo en nada. Pero si hubiera algo, si hubiera un trámite al final, que sea limpio. Que sea una casilla. Que sea una firma. Que sea un archivo que se cierre."

    "Médico" "¿Siente dolor? ¿Tiene alguna dolencia?"

    k "No."

    "Médico" "¿Alergias?"

    k "No."

    "Médico" "¿Algo que deba saber?"

    "{i}Kazuki lo mira.{/i}"

    k "No."

    "Escribano" "Firme aquí."

    "{i}Me da un impreso. Un papel más. Un papel que dice que todo está en orden, que se han cumplido los trámites, que la ejecución se va a practicar conforme a la ley. Lo leo. Lo firmo. La tinta es azul. El sello es rojo. La fecha es hoy. La hora está en blanco.{/i}"

    "{i}Yo la veo en blanco, y pienso que esa es la única casilla que no voy a rellenar, la única que se queda vacía: la hora, la hora exacta, que no me la van a decir, que no me la pueden decir.{/i}"

    "{i}Y que sin embargo ya está escrita, ya está escrita en alguna parte, en un reloj, en una orden, en un corazón, y que solo falta que alguien la ponga en el papel, y no lo van a hacer, y yo lo prefiero, prefiero la casilla vacía, la casilla limpia.{/i}"

    "Director" "¿Alguna última declaración?"

    "{i}Un largo silencio, y la sala espera, y la soga cuelga, y la luz blanca me mira, y digo la verdad, que es lo único que me queda, la única cosa que no es un trámite.{/i}"

    k "No tengo nada que declarar. No voy a pedir perdón. No voy a pedir clemencia. No voy a decir que me arrepiento, porque arrepentirse es fácil, arrepentirse es una palabra, y las palabras no pagan."

    k "Solo digo que estoy aquí, que me van a matar, y que no tengo nada más que decir."

    "{i}Silencio. El director asiente. El sacerdote baja la cabeza. El médico me mira con una cosa que no sé si es respeto o es horror. El escribano anota.{/i}"

    hide fg kazuki_moderno with dissolve

    "{i}La soga se balancea un poco, sola, sin viento, como si respirara.{/i}"

    return
