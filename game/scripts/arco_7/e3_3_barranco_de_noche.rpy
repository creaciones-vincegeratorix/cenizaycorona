label a7_e3_3:
    $ vn_current_scene = "a7_e3_3"
    $ save_name = _("Final Malo 3 · El barranco, de noche")
    scene bg a7_e3_3 with fade

    show fg sera at center with dissolve

    "{i}Sera lo sostiene contra su pecho. La luna sobre el Continente Demoníaco es de un color que no tiene nombre porque este mundo no se molestó en ponerle nombre a los colores que asustan.{/i}"

    sera "{i}(Hablando sola, bajito, como quien cuenta cuentos){/i} Te cuento una cosa. Mi padre me dejó en una posada y me dijo que volvía en septiembre. Septiembre pasó. Luego pasó otro."

    sera "Yo aprendí a quedarme quieta. ¿Sabes lo que es quedarse quieta? Es esperar sin parecer que esperas. Me salía bien. Me salía muy bien."

    kn "Se le nota."

    sera "Y luego llegas tú. Que eres un desastre. Y por primera vez no me da pena quedarme quieta contigo."

    "{i}Él intenta decir algo y solo sale un ruido.{/i}"

    sera "Shh. Shh. Ya. Ya está. No hables."

    "{i}Muere en esa posición, con la cabeza en el pecho de una mujer que lo quería con la única clase de amor que sabía dar, que era un amor con agujeros por donde se le escapaba todo.{/i}"

    sera "{i}(Al rato, al cadáver, con voz de todos los días){/i} Bueno. Se acabó."

    "{i}Sera lo deja en el suelo, se limpia la espada con el pelo de él —una costumbre suya, no se sabe de dónde la sacó— y se queda mirando la luna un rato largo.{/i}"

    "{i}Luego se levanta, recoge las provisiones que compró en el cruce, porque Sera es una mujer práctica y la práctica es lo único que le queda, y se va hacia el sur sin mirar atrás.{/i}"

    hide fg sera with dissolve

    "{i}No llora. Llora un poco más adelante, ya sin que nadie la vea, y no se sabe por quién.{/i}"

    $ vn_cuerpo = "muerto"
    $ vn_voz = "kazuki"
    $ vn_bruja = "viva"
    $ vn_humanos = "en_guerra"
    $ vn_final_alcanzado = _("Final Malo 3 — La que no llegó")

    return "fin_historia"
