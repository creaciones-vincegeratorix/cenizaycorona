## Arco 1 — Capítulo 3, Escena 3.3: Decisión: la primera noche

label a1_e3_3:
    $ vn_current_scene = "a1_e3_3"
    $ save_name = _("Arco 1 · La primera noche")
    scene bg a1_e3_3 with fade

    "{i}La casa respira en la oscuridad. Mara duerme de espaldas. Al otro lado del pasillo, la puerta de los niños permanece entornada.{/i}"

    menu:
        "Cómo dormir en la casa:"

        "Imitar al sacerdote; ser el padre perfecto":
            return "a1_e4_1"

        "Confesar algo a Mara; pedirle ayuda":
            $ vn_confeso_mara = True
            return "a1_e3_4"

        "Leer el diario de Eberardo; estudiar la casa":
            return "a1_e3_5"
