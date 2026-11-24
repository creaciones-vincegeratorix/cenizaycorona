################################################################################
## Escena 5.1 — Brumalbajo, otra vez

label a5_e5_1:
    $ vn_current_scene = "a5_e5_1"
    $ save_name = _("Arco 5 · Brumalbajo, otra vez")
    scene bg a5_e5_1 with fade

    "{i}El valle donde nació todo. La niebla del valle. La misma niebla de aquella madrugada en que un cuerpo prestado salió por la ventana de una casa de adobe con una higuera.{/i}"

    show fg kazuki_en_vorgath at center with dissolve

    kn "Brumalbajo. Otra vez. Anoto: el mundo tiene dos metros cuadrados y da vueltas."

    kn "Anoto: he vuelto al sitio donde empecé y ahora traigo cuarenta mil demonios detrás y una condesa enfrente y un libro de rayas en el bolsillo."

    hide fg kazuki_en_vorgath with dissolve

    "{i}Varga ha elegido el valle. Varga ha elegido bien: el valle estrecha, la niebla ciega a los Ojos Demoníacos y la caballería humana conoce el terreno.{/i}"

    show fg varga at center with dissolve

    "{i}A caballo, en la boca del valle, Varga habla con la voz plana de siempre.{/i}"

    varga "No hay que ganar. Hay que aguantar. Si aguantamos el valle, ellos pierden el invierno."

    hide fg varga with dissolve
    return "a5_e5_2"
