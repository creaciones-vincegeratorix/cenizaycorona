## Arco 1 — Capítulo 6, Escena 6.1: Decisión: la huida

label a1_e6_1:
    $ vn_current_scene = "a1_e6_1"
    $ save_name = _("Arco 1 · La huida")
    scene bg a1_e6_1 with fade

    show fg duran at center with dissolve

    "{i}El cuerpo está en el umbral. Duran, a tres varas, con la lanza baja. La aldea detrás. La casa detrás. La ventana detrás. El bosque delante, al final de la calle, al final del corral, al final del tejado.{/i}"

    menu:
        "La huida: ¿qué haces en el umbral?"

        "Huir por el tejado y el bosque, a pie, de noche":
            hide fg duran with dissolve
            return "a1_e6_2"

        "Huir por la ventana del desván, con el caballo, ahora":
            $ vn_huida_caballo = True
            hide fg duran with dissolve
            return "a1_e6_3"

        "Delatarse; abrir los brazos y confesar":
            hide fg duran with dissolve
            return "a1_e6_4"

        "Quedarse; dudar; intentar ser Eberardo una noche más":
            hide fg duran with dissolve
            return "a1_e6_5"

        "Seguir con el rehén; tomar a Elena" if vn_rehen_elena:
            hide fg duran with dissolve
            return "a1_e6_6"
