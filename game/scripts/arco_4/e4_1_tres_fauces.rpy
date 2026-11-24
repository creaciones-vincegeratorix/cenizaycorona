label a4_e4_1:
    $ vn_current_scene = "a4_e4_1"
    $ save_name = _("Arco 4 · Las tres fauces")
    scene bg a4_e4_1 with fade

    "{i}Capítulo 4 — La corte.{/i}"

    "{i}La corte de Vorgath tiene tres bandos y los tres se llaman a sí mismos de maneras ridículas: los Devoradores, los Viejos, y los que no tienen nombre porque no tienen peso. Kazuki los estudia como estudiaba las carpetas: con una lupa y sin ganas.{/i}"

    show fg eberardo_poseido at left with dissolve
    show fg sera at right with dissolve

    "{i}En una taberna del mercado, Sera señala un croquis dibujado con carbón sobre la madera.{/i}"

    sera "Los Devoradores quieren guerra con los humanos porque la guerra da esclavos y los esclavos dan maná. Los Viejos quieren quedarse como están porque como están les va bien. Los sin nombre son todos los demás, que son casi todos."

    ke "¿Y Vorgath?"

    sera "Vorgath quiere lo que quiera Vorgath. Ese es el problema y esa es la oportunidad."

    kn "Anoto: ella dice \"oportunidad\" y le tiembla la comisura del labio. Anoto: la gente depresiva es la mejor calculadora del mundo, porque ya no tiene nada que perder y por eso hace las cuentas rectas."

    hide fg sera with dissolve
    hide fg eberardo_poseido with dissolve

    return "a4_e4_2"
