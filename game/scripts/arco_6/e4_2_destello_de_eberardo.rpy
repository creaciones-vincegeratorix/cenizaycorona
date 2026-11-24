################################################################################
## Escena 4.2 — El destello de Eberardo

label a6_e4_2:
    $ vn_current_scene = "a6_e4_2"
    $ save_name = _("Arco 6 · El destello de Eberardo")
    scene bg a6_e4_2 with fade

    "{i}Cincuenta años después de Liria. Una noche de tormenta en el cráter. Kazuki está solo en el escritorio, sumando.{/i}"

    show fg kazuki_en_vorgath at center with dissolve

    eb_int "{i}(por primera vez en décadas, bajito, con voz de iglesia){/i} Padre nuestro."

    "{i}Kazuki deja el cálculo.{/i}"

    eb_int "{i}(débil){/i} Que estás en el cielo."

    kn "Ah. Tú."

    eb_int "Santificado sea tu nombre."

    kv "{i}(en voz alta, al cuarto vacío){/i} Llevo cincuenta años sin oírte. ¿Y ahora?"

    eb_int "{i}(cada vez más lejos){/i} Venga a nosotros tu reino. Hágase tu voluntad."

    "{i}Se apaga. No vuelve.{/i}"

    kn "Hágase tu voluntad. Se la hice. Se la hice y miren dónde estamos."

    "{i}Luego, en voz baja, casi sin darse cuenta, Kazuki termina la oración. No sabe por qué. El cuerpo insiste. El cuerpo siempre insiste.{/i}"

    kn "Interesante la cuestión de los límites. El límite no está en la muerte, que es un trámite."

    kn "El límite está en el sitio donde uno deja de recordar cómo se hacía una cosa sencilla, como atarse un zapato o querer a una persona sin que suene a factura."

    hide fg kazuki_en_vorgath with dissolve

    return
