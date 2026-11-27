################################################################################
## Escena 5.4 — Epílogo y Lo que queda

label a6b_e5_4:
    $ vn_current_scene = "a6b_e5_4"
    $ save_name = _("Arco 6b · Lo que queda")

    if vn_ren_epilogo == "volver":
        scene black with fade
        centered "{size=32}{b}Epílogo A{/b}{/size}\n\n{size=24}Tokio, un año después{/size}"

        show fg ren at center with dissolve

        "{i}Una oficina. Un tren. Una lluvia fina. Ren Kagami, con veinte años o con diecisiete, nadie lo sabe, trabaja en una empresa de logística.{/i}"

        "{i}Cuenta: pedidos, rutas, retrasos. No usa el reloj: está en un cajón, apagado, con la marca borrada. Su madre lo llama por teléfono. Él no recuerda su cara, pero recuerda que la quiere.{/i}"

        "{i}A veces, a las seis, oye campanas que no están. Mira por la ventana. La gente pasa. Nadie lo reconoce. Es un hombre que cuenta. Eso es todo.{/i}"

        ren "{i}(en voz baja, a nadie){/i} Llegué tarde."

        hide fg ren with dissolve

    else:
        scene black with fade
        centered "{size=32}{b}Epílogo B{/b}{/size}\n\n{size=24}La frontera, un año después{/size}"

        scene bg a6b_e5_4 with fade
        show fg ren at center with dissolve

        "{i}Un pueblo pequeño, con un campo de lápidas al fondo. Ren Kagami, con el pelo blanco en las sienes, las manos vendadas, trabaja en la tierra: siembra fresnos, entierra a los muertos, ayuda a los que vuelven.{/i}"

        "{i}Aya le lleva pan. Liora pasa una vez al mes, con la lista, y se queda un rato.{/i}"

        "{i}La Iglesia ha puesto una estatua del héroe en Millishion; Ren no la ha visto. No quiere verla. No es modestia: es que la estatua no tiene cara, y él prefiere que no la tenga.{/i}"

        ren "{i}(a Aya, con el pan en la mano){/i} ¿Y si no valió la pena?"

        aya "{i}(con la pala en la mano){/i} Eso no se pregunta. Se siembra."

        "{i}Siembra. El fresno queda plantado, torcido, con la tierra apretada. No va a crecer bien. Igual crece.{/i}"

        hide fg ren with dissolve

    ## Cierre compartido — Lo que queda
    scene bg a6b_e5_4 with fade

    "{i}La cámara sube. El campo de lápidas, la aldea, el valle, el cráter lejano. La luz de la tarde es una luz normal, ni dorada ni roja: una luz de todos los días, que no sabe lo que ha pasado.{/i}"

    aya "{i}(voz en off, años después, contándoslo a un niño){/i} El héroe vino. Tenía diecisiete años y un reloj. No salvó a todos. Salvó a los que quedaban."

    aya "Después se fue o se quedó, depende de a quién se lo preguntes. La gente libre sembró. La gente libre enterró. La gente libre contó. Y la gente libre, que es lo que hacemos, siguió."

    "Niño" "¿Y fue feliz?"

    aya "No. No tuvo por qué."

    "Niño" "¿Y valió la pena?"

    aya "{i}(una pausa larga, con el sonido del viento en el fresno){/i} Eso no se pregunta. Se siembra."

    "{i}Silencio. Las campanas de la aldea tocan tres veces, arrastradas, como si las arrastraran. La corona de la Iglesia sigue colgada en la pared de la Catedral, polvorienta, con una tela encima.{/i}"

    "{i}La ceniza sigue en el suelo, en los campos, en el aire, en la ropa. Nadie la limpió. Nadie la va a limpiar.{/i}"

    aya "La corona colgó en la pared. La ceniza siguió en el suelo. Nadie dijo que hubiera valido la pena. Nadie tuvo que decirlo."

    scene black with fade

    "{i}Las campanas siguen sonando, solas, sin nadie que las toque.{/i}"

    $ vn_ruta = "heroica"
    $ vn_humanos = "libres"
    $ vn_final_alcanzado = _("Final Canónico — La Victoria del Héroe")
    $ vn_final_video = "vid_a6b_heroe_victoria"

    return "fin_historia"
