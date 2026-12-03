label a3_e3_3:

    $ vn_current_scene = "a3_e3_3"
    $ save_name = _("Arco 3 · Lo que se rompe")

    scene bg a3_e3_3 with fade
    show fg sera at left with dissolve

    "El canal respira. Los cuervos se posan. Sera se queda dormida contra el pretil, con la espada entre las rodillas. No se fía. Yo tampoco me fío."

    "Nos dormimos dos extraños que se han salvado la vida sin conocerse, que duermen a dos metros como dos cuchillos que se han cruzado y no se han roto."

    hide fg sera with dissolve

    "Antes de dormirme, el cuerpo de Eberardo habla. No reza. Dice un nombre. Un nombre de mujer."

    eb_int "{i}(muy bajo, como quien firma un papel){/i} Mara..."

    kn "Calla. Mara está muerta. Mara está muerta por tu culpa. Mara está muerta por mi culpa. No pronuncies ese nombre en el cuerpo que la besaba."

    eb_int "{i}(un hilo){/i} Yo la quería."

    kn "La querías y la usaste. Yo no sé usar. Yo solo sé llenar. Llena tu boca de silencio."

    "Se calla. Me duermo. En el sueño, una mujer con una espada me mira sin asco y sin piedad, y yo me enamoro y me descompongo, una y otra vez, como un trámite eterno."

    menu:
        "¿Qué haces con la mujer?"

        "Confiar en ella":
            "Le cuentas una verdad a medias: el nombre de Eberardo, la huida, el precio. Ella te deja quedarte."
            return "a3_e4_1"

        "Mentirle":
            "Le cuentas que eres un sacerdote inocente perseguido por la Iglesia. Ella sabe que mientes, pero no lo dice."
            "Salís de Puerto Viento hacia una cueva que huele a cobre, y frente al fuego azul ella empieza a hablar de una casa con ventanas tapiadas."
            return "a3_e4_2"

        "Atacarla mientras duerme":
            $ a3_rama_final = "ataque"
            "Intentas quitarte de encima a la única persona que te ha mirado sin asco. Ella despierta antes de que tus dedos rocen su garganta."
            "Su espada detiene el golpe en seco y te obliga a retroceder hacia la carretera de Gaslow, solo y expuesto frente a los cazadores que siguen tu rastro."
            return "a3_e7_4"
