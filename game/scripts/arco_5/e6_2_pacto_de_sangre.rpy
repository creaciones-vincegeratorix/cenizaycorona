################################################################################
## Escena 6.2 — El pacto de sangre

label a5_e6_2:
    $ vn_current_scene = "a5_e6_2"
    $ save_name = _("Arco 5 · El pacto de sangre")
    scene bg a5_e6_2 with fade

    "{i}El asalto se produce de noche y se salda con tres mil muertos de cada lado y con la fortaleza abierta por una puerta falsa. Dentro, la guarnición se rinde con condiciones.{/i}"

    "{i}Y aquí hay una escena que se narra entera porque es la que define el arco: la sala del mando de la fortaleza, con el comandante rendido de rodillas, con la espada en el suelo, con sesenta civiles al fondo, con niños entre los civiles.{/i}"

    show fg kazuki_en_vorgath at left with dissolve
    show fg sera_demonio at right with dissolve

    "{i}El comandante rendido, de rodillas, tiene la cara roja de la vergüenza.{/i}"

    "Comandante rendido" "Padre. Nosotros entregamos. Con condiciones."

    "{i}Sentado en la silla del comandante, con el mazo entre las piernas, Kazuki responde.{/i}"

    kv "Diga."

    "Comandante rendido" "Que se respete a los civiles."

    "{i}Silencio. El silencio de la sala del mando de Piedra Nieve es el silencio más largo de este arco y se mide en el tiempo que tarda un hombre en decidir qué clase de monstruo quiere ser.{/i}"

    "{i}Sera, de pie detrás, con la mano en el pomo, mira la pared. Sera no mira. Sera espera.{/i}"

    menu:
        "La rendición de Piedra Nieve. ¿Qué clase de pacto firmas?"

        "Aceptar con condiciones — los civiles salen libres, la guarnición se marca":
            $ vn_rendicion_piedra = "condiciones"
            $ vn_rompio_palabra = False
            "{i}Firmas un pacto de sangre con el comandante: los civiles salen libres, la guarnición se marca. Ganas una fortaleza y un precedente.{/i}"
            hide fg sera_demonio with dissolve
            hide fg kazuki_en_vorgath with dissolve
            return "a5_e7_1"

        "Pacto de sangre total — marcar a todos, civiles incluidos":
            $ vn_rendicion_piedra = "total"
            $ vn_rompio_palabra = False
            "{i}Marcas a todos, civiles incluidos. Ganas el paso y pierdes para siempre cualquier posibilidad de paz.{/i}"
            hide fg sera_demonio with dissolve
            hide fg kazuki_en_vorgath with dissolve
            return "a5_e7_1"

        "Romper la palabra — dejarlos salir y cazarlos en el paso":
            $ vn_rendicion_piedra = "romper"
            $ vn_rompio_palabra = True
            "{i}Los dejas salir y los cazas en el paso. Nadie vuelve a rendirse ante ti. La guerra se alarga tres años.{/i}"
            hide fg sera_demonio with dissolve
            hide fg kazuki_en_vorgath with dissolve
            return "a5_e7_1"
