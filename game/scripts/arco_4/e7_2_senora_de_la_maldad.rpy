label a4_e7_2:
    $ vn_current_scene = "a4_e7_2"
    $ save_name = _("Arco 4 · La señora de la maldad")
    scene bg a4_e7_2 with fade

    "{i}Lo que viene después se llama, en las crónicas que se escribirán siglos más tarde, \"el año de los dos\".{/i}"

    "{i}El pueblo del cráter le pone nombre a las cosas rápido: a ella la llaman la Señora de la Ceniza, a él le siguen llamando el Confesor, y a los dos juntos, los Amantes de Ceniza, que suena a poema y es un insulto y es un título y es lo único cierto que se puede decir de ellos.{/i}"

    show fg kazuki_en_vorgath at left with dissolve

    kn "Anoto: ella manda la espía y la limpieza. Anoto: es demasiado buena. Anoto: la gente rota es buena en los oficios de la limpieza porque ya no tiene asco y porque ya no tiene sueño y porque sabe esperar."

    show fg sera_demonio at right with dissolve

    "{i}Sera se pone una corona pequeña de hierro negro. No le queda. Se la pone igual.{/i}"

    "{i}Habla al espejo, con la boca torcida.{/i}"

    sera "Soy la señora de la maldad."

    kv "Eres la señora de la maldad."

    "{i}Me mira por el espejo.{/i}"

    sera "¿Y usted?"

    kv "Yo soy el trámite."

    "{i}Y se ríen los dos, y la risa sube por el cráter, y el cráter la devuelve un poco más grande, como hacen las cuevas con todo lo que se les echa dentro.{/i}"

    menu:
        "{i}La primera noche juntos en el trono.{/i}"

        "Quedarse.":
            "{i}Nadie dice nada más. Sera se quita la corona de hierro negro y la deja sobre la mesa. Alguien apaga la lámpara de aceite y la cámara se queda en la oscuridad.{/i}"
            hide fg sera_demonio with dissolve
            hide fg kazuki_en_vorgath with dissolve
            scene black with fade
            return "a4_e7_3"

        "Ir al salón.":
            "{i}Te vas a trabajar al salón del trono, entre mapas de hueso y listas de tributos. Ella se queda en la habitación sin apagar la lámpara, mirando el techo, y no duerme.{/i}"
            hide fg sera_demonio with dissolve
            hide fg kazuki_en_vorgath with dissolve
            scene black with fade
            return "a4_e7_3"
