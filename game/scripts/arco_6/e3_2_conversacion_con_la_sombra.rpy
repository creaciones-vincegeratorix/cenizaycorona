################################################################################
## Escena 3.2 — La conversación con la sombra

label a6_e3_2:
    $ vn_current_scene = "a6_e3_2"
    $ save_name = _("Arco 6 · La conversación con la sombra")
    scene bg a6_e3_2 with fade

    "{i}La mandan a traerla. Tardan ocho meses. Llega viva, que es un milagro pequeño y Kazuki odia los milagros pequeños porque dan esperanza y la esperanza es pegajosa.{/i}"

    "{i}La celda de recepción es cómoda: mesa, dos sillas, pan, vino, una vela.{/i}"

    "{i}Kazuki aprendió de los trámites de su vida pasada que un interrogatorio con silla dura produce sillas duras y que uno con silla blanda produce lo que uno quiera oír.{/i}"

    show fg kazuki_en_vorgath at left with dissolve
    show fg elena_adulta at right with dissolve

    elena "{i}(entrando, sin mirarlo, sentándose, comiéndose el pan){/i} Vaya. Pan bueno."

    kv "Elena."

    elena "{i}(con la boca llena){/i} Padre."

    "{i}El silencio que viene después es de los que se miden en meses.{/i}"

    elena "{i}(sin levantar la vista){/i} ¿Mi madre?"

    kv "Vive."

    elena "¿Vive o está viva?"

    kn "Viva o está viva. La pregunta más fina que me han hecho en dos vidas."

    "{i}No la mata. No la suelta tampoco. La manda a una casa del campo, con guardia, con libros, con una ventana.{/i}"

    "{i}Es la peor de las decisiones posibles y lo sabe, y la toma igual, porque matarla sería un trámite y soltarla sería un trámite.{/i}"

    "{i}Y encerrarla sin hacer nada es lo único que se parece a lo que un sacerdote de Liria habría hecho y el cuerpo, el cuerpo insiste.{/i}"

    elena "{i}(al irse, desde la puerta, sin volverse){/i} ¿Sabe lo peor? Que me acuerdo de cuando usted me curó el brazo roto. Y me acuerdo bien."

    hide fg elena_adulta with dissolve

    "{i}Se va. Kazuki se queda mirando el pan a medio comer.{/i}"

    hide fg kazuki_en_vorgath with dissolve

    return
