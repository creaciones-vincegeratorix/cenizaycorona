## Arco 1 — Capítulo 2, Escena 2.2: Decisión: el inquilino

label a1_e2_2:
    $ vn_current_scene = "a1_e2_2"
    $ save_name = _("Arco 1 · El inquilino")
    scene bg a1_e2_2 with fade

    show fg eberardo at center with dissolve

    "{i}La lámpara arde despacio en la habitación vacía. Detrás de los dientes, en el fondo de la garganta, sigue el inquilino.{/i}"

    menu:
        "Qué hacer con la voz de Eberardo:"

        "Apretar la tapa; seguir el trámite":
            hide fg eberardo with dissolve
            return "a1_e2_3"

        "Responderle; preguntarle quién eres":
            hide fg eberardo with dissolve
            return "a1_e2_4"
