## Arco 2 · Escena 2.3 — Decisión: cómo ganar el pasaje

label a2_e2_3:
    $ vn_current_scene = "a2_e2_3"
    $ save_name = _("Arco 2 · Decisión: cómo ganar el pasaje")
    scene bg a2_e2_3 with fade

    "{i}Un callejón entre el mercado y las tabernas. Una taberna llamada «El Grifo Roto». Un cartel del gremio de aventureros.{/i}"
    show fg eberardo_poseido at center with dissolve
    kn "Necesito dinero. Necesito un nombre que no sea Eberardo. Necesito un sur, un puerto, un barco, un mar. Todo eso se compra, y lo que no se compra se roba, y lo que no se roba se vende."
    kn "Yo tengo una mercancía que no se pudre: este cuerpo cura. Cuatro segundos, una luz, una herida que se cierra. En Ashwick, un sanador es una vaca lechera con brazos."
    kn "El problema es que un sanador de verdad es de la Iglesia, y la Iglesia pone carteles, y los carteles ponen recompensas, y las recompensas ponen gente con lancetas en las plazas."

    menu:
        kn "Necesito dinero, un nombre nuevo y un pasaje hacia el sur."

        "Curar en la plaza de los esclavos, a la vista de todos.":
            return "a2_e2_4"

        "Buscar a un tratante de caravanas, Corvin, y ofrecerle el servicio a cambio de paso.":
            $ vn_trato_corvin = True
            return "a2_e2_5"

        "Robar a un cliente borracho en la taberna del Grifo Roto.":
            return "a2_e2_6"
