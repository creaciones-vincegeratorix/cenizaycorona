################################################################################
## Escena 2.3 — El informe de Sera

label a6_e2_3:
    $ vn_current_scene = "a6_e2_3"
    $ save_name = _("Arco 6 · El informe de Sera")
    scene bg a6_e2_3 with fade

    "{i}Sera lleva el espionaje y la limpieza. Es buena. Es demasiado buena.{/i}"

    show fg kazuki_en_vorgath at left with dissolve
    show fg sera_demonio at right with dissolve

    sera "{i}(sobre el escritorio, sin sentarse){/i} Hay doce celdas en la costa. Las siete del sur ya. Las del norte en dos semanas. ¿Los niños?"

    kv "¿Qué niños?"

    sera "Los de las celdas del norte."

    "{i}Un silencio largo. Los dos saben lo que significa la pregunta y los dos saben que no la van a responder con palabras.{/i}"

    kn "Ella pregunta porque soy el único que puede contestar y yo no contesto porque la respuesta me la tengo que guardar para el espejo."

    kn "Y el espejo ya no me devuelve la cara del sacerdote. El espejo me devuelve un mueble."

    sera "{i}(pasados los segundos, recogiendo los papeles){/i} Ya está. Ya está, ya está."

    hide fg sera_demonio with dissolve

    "{i}Sera se va. Sabe cerrar puertas sin hacer ruido. Es un talento que aprendió joven y que ahora usa para lo que sea.{/i}"

    $ vn_cuerpo = "vorgath"
    $ vn_voz = "kazuki"
    $ vn_aliada = "sera_demonio"
    $ vn_ruta = "oscura"
    $ vn_humanos = "esclavizados"

    hide fg kazuki_en_vorgath with dissolve

    return
