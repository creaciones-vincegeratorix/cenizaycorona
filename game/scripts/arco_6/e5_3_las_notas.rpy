################################################################################
## Escena 5.3 — Las notas

label a6_e5_3:
    $ vn_current_scene = "a6_e5_3"
    $ save_name = _("Arco 6 · Las notas")
    scene bg a6_e5_3 with fade

    "{i}Kazuki vuelve a escribir notas. Es lo único que le queda de aquella vida de veintisiete años en una oficina de Tokio: la costumbre de anotar.{/i}"

    show fg kazuki_en_vorgath at center with dissolve

    kn "Nota uno: el imperio funciona. Cuesta imaginárselo pero funciona."

    kn "Nota dos: Sera tiene un monumento en el cráter que ella habría odiado. Lo dejo porque no se me ocurre nada que no odiase."

    kn "Nota tres: quedan huevos. Siempre quedan huevos ahora. Tengo graneros enteros."

    kn "Y sin embargo el otro día me acuerdo de aquella mañana en que no quedaban huevos y me acuerdo mejor que de cualquier batalla."

    kn "Nota cuatro: mañana hay cola."

    kn "Nota cinco: mañana hay cola."

    kn "Nota seis: mañana hay cola."

    menu:
        "La última nota que queda por archivar (no salva nada):"

        "Anotar que perdonaste a Elena":
            $ vn_ultima_decision = "perdonar"
            "{i}La mandaste al exilio con una renta cuando aún vivía. Elena no perdonó y no olvidó, pero vivió.{/i}"

        "Devorar a Eberardo del todo":
            $ vn_ultima_decision = "devorar_eberardo"
            "{i}Te tomas el último destello que queda de la voz del sacerdote y te lo comes. El imperio no se entera. Tú sí.{/i}"

        "Anotar que mataste a Sera":
            $ vn_ultima_decision = "matar_sera"
            "{i}La mataste antes de que envejeciera del todo, por piedad. Ella te dijo \"gracias\" y tú no se lo has perdonado en trescientos años.{/i}"

    "{i}Y así, en un escritorio de oro viejo, con cinco continentes encadenados y un cielo que no se acaba, un hombre que fue un monstruo y que ahora es un mueble sigue anotando las cosas del día, porque las cosas del día son lo único que no se le caen de las manos.{/i}"

    "{i}No hay redención. No la hay porque no la pidió y porque este mundo no la da. Solo hay un cuarto con una vela, un papel con tres cosas, y un reloj que no se para.{/i}"

    hide fg kazuki_en_vorgath with dissolve
    scene black with fade

    $ vn_cuerpo = "vorgath"
    $ vn_voz = "kazuki"
    $ vn_aliada = "sera_demonio"
    $ vn_ruta = "oscura"
    $ vn_humanos = "esclavizados"
    $ vn_final_alcanzado = _("Final Canónico Oscuro — Overlord (Ceniza y Corona)")
    $ vn_final_video = "vid_a6_overlord"

    return "fin_historia"
