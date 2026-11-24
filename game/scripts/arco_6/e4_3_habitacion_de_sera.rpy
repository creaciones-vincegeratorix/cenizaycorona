################################################################################
## Escena 4.3 — La habitación de Sera

label a6_e4_3:
    $ vn_current_scene = "a6_e4_3"
    $ save_name = _("Arco 6 · La habitación de Sera")
    scene bg a6_e4_3 with fade

    "{i}La última noche. Sera tiene ochenta y siete años y una espada oxidada colgada de la pared que ella misma no puede ya levantar.{/i}"

    show fg kazuki_en_vorgath at left with dissolve
    show fg sera_demonio at right with dissolve

    sera "{i}(con los ojos cerrados){/i} ¿Sigues ahí?"

    kv "Sigo."

    sera "Quédate un poco más. Que yo me voy a dormir y luego ya."

    "{i}Él se queda. Se queda mucho más de lo que un señor del mundo debería quedarse quieto.{/i}"

    sera "{i}(antes de dormirse, con una sonrisa de la que ella misma se asombra){/i} Oye. Fue bonito. A su manera. Fue muy feo y fue muy bonito."

    kn "Fue muy feo y fue muy bonito. Con eso me la entierro."

    hide fg sera_demonio with dissolve

    "{i}Muere. El cráter no hace ruido. El cráter nunca hace ruido.{/i}"

    $ vn_cuerpo = "vorgath"
    $ vn_voz = "kazuki"
    $ vn_aliada = "sera_demonio"
    $ vn_ruta = "oscura"
    $ vn_humanos = "esclavizados"

    hide fg kazuki_en_vorgath with dissolve

    return
