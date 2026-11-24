## Arco 1 — Capítulo 4, Escena 4.4: Decisión: la testigo

label a1_e4_4:
    $ vn_current_scene = "a1_e4_4"
    $ save_name = _("Arco 1 · La testigo")
    scene bg a1_e4_4 with fade

    show fg elena at center with dissolve

    "{i}Elena coge su caballo en el establo. Elena se pone el cuchillo en la cintura. Elena va a salir por la verja, hacia el cuartel de la guardia, hacia el capitán Duran. El cuerpo lo ve desde la ventana.{/i}"

    menu:
        "La testigo: ¿qué hacer con Elena?"

        "Dejarla ir; que la aldea sepa":
            hide fg elena with dissolve
            return "a1_e5_1"

        "Tomarla como rehén; cerrar la verja":
            $ vn_rehen_elena = True
            hide fg elena with dissolve
            return "a1_e4_5"

        "Sonreírle; negar todo; que dude":
            hide fg elena with dissolve
            return "a1_e4_6"
