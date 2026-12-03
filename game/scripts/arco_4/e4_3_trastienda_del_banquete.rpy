label a4_e4_3:
    $ vn_current_scene = "a4_e4_3"
    $ save_name = _("Arco 4 · La trastienda del banquete")
    scene bg a4_e4_3 with fade

    "{i}Detrás del salón, en un pasillo de servicio, Sera y Kazuki se paran a beber agua. Sera está pálida de la luz verde.{/i}"

    show fg eberardo_poseido at left with dissolve
    show fg sera at right with dissolve

    "{i}Habla bajito, rápido.{/i}"

    sera "Los Devoradores van a moverse en primavera. Tienen tres cabezas y quieren la cuarta."

    ke "¿Y nosotros qué tenemos?"

    sera "Tenemos a mí. Y tenemos que usted sabe contar cuentos y que Vorgath se duerme oyendo cuentos."

    "{i}Se miran. El pasillo huele a ceniza y a grasa de cocina.{/i}"

    "{i}Sera no aparta los ojos.{/i}"

    sera "Kazuki. ¿Usted me va a dejar al final de esto?"

    kn "La pregunta de las once de la noche. La pregunta que hacen los que se han quedado quietos toda la vida y que ya no aguantan más quedarse quietos."

    ke "No.{#llano}"

    sera "Bien."

    "{i}Y se arregla el pelo y vuelve al banquete como si nada, que es lo más valiente que he visto en dos vidas.{/i}"

    menu:
        "{i}El pacto con Sera.{/i}"

        "Pacto solo con Sera (dos contra el cráter).":
            $ vn_pacto_corte = "sera"
            kn "Nadie más en la mesa. Nadie a quien pagar después. Dos contra el cráter, y ninguna boca de sobra que pueda hablar antes de tiempo."

        "Pacto con los Devoradores (ganar un ejército, perder la sorpresa).":
            $ vn_pacto_corte = "devoradores"
            kn "Gorza quiere guerra y quiere un trono que no se duerma. Pactar con los Devoradores nos da un ejército en la puerta y nos quita la sorpresa; habrá que llegar antes que sus cuchillos."

        "Pacto con los Viejos (dinero, tiempo y un espía en la propia cama).":
            $ vn_pacto_corte = "viejos"
            kn "Los Viejos ofrecen oro, pasajes y paciencia. También meten un espía en nuestra propia cama. Acepto el riesgo: todos los trámites tienen letra pequeña."

    hide fg sera with dissolve
    hide fg eberardo_poseido with dissolve

    return "a4_e5_1"
