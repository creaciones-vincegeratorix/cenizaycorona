label a4_e4_2:
    $ vn_current_scene = "a4_e4_2"
    $ save_name = _("Arco 4 · El banquete de la luna verde")
    scene bg a4_e4_2 with fade

    "{i}Una vez al año el cráter celebra la luna verde, que es cuando el cielo de arriba se pone del color de una fruta podrida. Hay banquete. En el banquete de los demonios se come lo que se ha cazado en el año y se bebe lo que se ha destilado y se cuentan las deudas del año.{/i}"

    "{i}Kazuki está sentado a la mesa larga, tres puestos más abajo del trono. Sera está de pie detrás de él, que es el sitio de los que no tienen rango y que Sera ocupa con una dignidad que le llena la cara de algo que no es felicidad pero se le parece mucho.{/i}"

    show fg eberardo_poseido at left with dissolve
    show fg gorza at right with dissolve

    "{i}Una demonia Devoradora, enorme, con el cuello lleno de dientes de enemigos, se inclina sobre la mesa.{/i}"

    gorza "El del cuerpo prestado. Cuéntenos otra, cuéntenos otra de la caja de cristal."

    kn "Me han puesto un apodo. Cuando te ponen un apodo ya estás dentro. Anoto: el apodo más barato del mundo y el más peligroso."

    "{i}Cuenta otra. Cuenta la del certificado de defunción, ahora sí, y la mesa entera se calla un poco porque la de la defunción es buena y se le nota que es buena y que es verdad.{/i}"

    hide fg gorza with dissolve
    show fg vorgath at right with dissolve

    "{i}Desde el trono, Vorgath levanta la copa.{/i}"

    vorgath "¡Por el del cuerpo prestado! ¡Que se le preste otro cuando este se le acabe!"

    "{i}La mesa aplaude. Kazuki se levanta y hace una reverencia torcida, imitando al sacerdote, y la mesa aplaude más porque les hace gracia que un monstruo haga reverencias de cura.{/i}"

    kn "Anoto: la reverencia del cuerpo me ha salido sola. Anoto: el cuerpo de Eberardo lleva cuarenta años haciéndolas y no se le olvidan. Anoto: a veces me da miedo lo poco que se me olvida de él y a veces me da miedo lo mucho."

    hide fg vorgath with dissolve
    hide fg eberardo_poseido with dissolve

    return "a4_e4_3"
