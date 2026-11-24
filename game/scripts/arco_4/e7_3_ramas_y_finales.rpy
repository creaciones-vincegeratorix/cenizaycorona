label a4_e7_3:
    $ vn_current_scene = "a4_e7_3"
    $ save_name = _("Arco 4 · Los Amantes de Ceniza")
    scene bg a4_e7_3 with fade

    "{i}El año de los dos termina cuando la corte de Rikarisu deja de preguntar de dónde vino el cuerpo nuevo y empieza a obedecer la voz que sale de él.{/i}"

    show fg kazuki_en_vorgath at left with dissolve
    show fg sera_demonio at right with dissolve

    "{i}Los Amantes de Ceniza se quedan en el trono. Abajo, las tres fauces de la corte se ordenan en una sola fila; arriba, por la boca abierta del cráter, el viento trae noticias del mar y de los reinos humanos.{/i}"

    if vn_conto_cinco_vorgath:
        kn "Vorgath murió sabiendo lo de las cinco. Se llevó ese número bajo la piedra, pero en el salón abierto las paredes oyen más de lo que hablan. Algún día Sera recordará a quién se lo conté primero."

    if vn_pacto_corte == "devoradores":
        kn "Gorza y los Devoradores ya afilan las armas al pie del cráter. Piden la guerra que compraron con su pacto, y la guerra es solo el trámite siguiente."
    else:
        kn "Dos contra el cráter, y ahora el cráter entero cabe en una carpeta sobre la mesa. Solo falta mirar hacia el otro lado del estrecho."

    kv "Ya tenemos el trono, Sera. Ahora subimos."

    sera "Subimos."

    $ vn_cuerpo = "vorgath"
    $ vn_voz = "kazuki"
    $ vn_aliada = "sera_demonio"
    $ vn_ruta = "oscura"

    hide fg sera_demonio with dissolve
    hide fg kazuki_en_vorgath with dissolve
    scene black with fade

    return "arco_5"
