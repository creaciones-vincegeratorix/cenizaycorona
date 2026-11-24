label a4_e7_1:
    $ vn_current_scene = "a4_e7_1"
    $ save_name = _("Arco 4 · La mañana del trono")
    scene bg a4_e7_1 with fade

    "{i}Capítulo 7 — Los amantes de ceniza.{/i}"

    "{i}Amanece dentro del cráter con un color de huevo batido. El salón está hecho añicos. Los dos lo limpian ellos mismos, porque no hay a quién llamar todavía y porque limpiar es lo único que se parece a rezar cuando uno ya no reza.{/i}"

    show fg kazuki_en_vorgath at left with dissolve
    show fg sera_demonio at right with dissolve

    "{i}Sera se sienta en el trono de hueso, con las piernas encogidas, probándolo. No le queda. Se ríe.{/i}"

    sera "Feo."

    "{i}Desde abajo, pasando un trapo por las losas manchadas de ceniza, levanto la vista hacia ella.{/i}"

    kv "Tuyo también."

    sera "No quiero un trono."

    kv "Lo sé. Por eso te lo doy."

    "{i}Sera baja del trono. Se le acerca. Le pone la frente en el esternón, que es la altura a la que le llega ahora, y se queda así un rato largo, quieta, como sabía quedarse quieta de pequeña, solo que esta vez se queda quieta porque quiere.{/i}"

    "{i}Habla contra el pecho de ceniza.{/i}"

    sera "Oye. ¿Y ahora qué?"

    kv "Ahora subimos."

    hide fg sera_demonio with dissolve
    hide fg kazuki_en_vorgath with dissolve

    return "a4_e7_2"
