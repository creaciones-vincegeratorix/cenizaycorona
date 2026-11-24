################################################################################
## Escena 5.2 — La mañana de la batalla

label a5_e5_2:
    $ vn_current_scene = "a5_e5_2"
    $ save_name = _("Arco 5 · La mañana de la batalla")
    scene bg a5_e5_2 with fade

    "{i}La batalla del valle dura once horas y no se narra por los héroes porque no los hay: se narra por los detalles, que es como se recuerdan las batallas de verdad.{/i}"

    "{i}Se narra por el barro. Se narra por un tambor que se desafina a las nueve y cuarto. Se narra por un jinete humano que se cae del caballo y se levanta y vuelve a caer y ya no se levanta.{/i}"

    "{i}Se narra por un demonio joven de la raza Migurd que vomita de miedo antes de cargar y carga igual.{/i}"

    show fg sera_demonio at right with dissolve

    "{i}Sera, a caballo y con la espada desnuda, grita una orden en lengua demoníaca.{/i}"

    sera "¡Por el paso! ¡Por el paso, no por la niebla! ¡Que se abran!"

    "{i}La niebla se llena de maná. Sera hace agua y viento, que son sus dos magias, y la niebla se vuelve algo concreto, algo que empuja.{/i}"

    show fg kazuki_en_vorgath at left with dissolve

    "{i}En el centro de la línea, con un mazo de hueso que heredó de Vorgath, Kazuki piensa.{/i}"

    kn "Anoto: soy un archivador con un mazo de trescientos kilos. Anoto: el mundo es un chiste mal contado."

    menu:
        "La batalla del valle. ¿Cómo resolver el paso?"

        "Arriesgar a Sera — mandarla romper el paso con toda su magia":
            $ vn_arriesgo_sera = True
            "{i}Mandas a Sera romper el paso con toda su magia. Ganas el valle y ella queda hecha polvo durante dos meses.{/i}"
            hide fg sera_demonio with dissolve
            hide fg kazuki_en_vorgath with dissolve
            return "a5_e5_3"

        "Guardar fuerzas — aguantar la línea sin magia grande":
            $ vn_arriesgo_sera = False
            "{i}Aguantas la línea sin magia grande. Pierdes el valle, pero ganas al ejército entero vivo.{/i}"
            hide fg sera_demonio with dissolve
            hide fg kazuki_en_vorgath with dissolve
            return "a5_e5_3"
