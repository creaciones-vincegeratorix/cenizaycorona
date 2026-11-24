## Arco 2 · Escena 5.4 — Opción A: la campaña

label a2_e5_4:
    $ vn_current_scene = "a2_e5_4"
    $ save_name = _("Arco 2 · Opción A: la campaña")
    scene bg a2_e5_4 with fade

    "{i}Un campamento de campaña, con tiendas de lona y un hospital de campaña que es un cobertizo. El olor a vino, a hierro, a carne quemada.{/i}"
    show fg eberardo_poseido at center with dissolve
    kn "El campamento del Barón es una oficina de guerra. Todo está anotado: las bajas, las raciones, los caballos, los hombres que se desangran."
    kn "Yo entro en el cobertizo y el olor me golpea: vino agrio, hierro, carne quemada, el dulzón de las tripas. Hay doce camillas. Hay tres hombres que ya no están en ellas."
    kn "Hay uno que tiene el vientre abierto y que me mira con los ojos de los que saben. Lo curo. La luz entra, el vientre cierra, el hombre llora. El cuerpo gasta. El pozo pide. El siguiente. Y el siguiente."
    kn "Hasta que el pozo se queda quieto, y el cuerpo se queda vacío, y yo salgo del cobertizo con las manos temblando y una sed que es un incendio."
    kn "El Barón me paga. El Barón me da una bolsa y un nombre nuevo y una escolta de dos hombres que no me quitan el ojo de encima. El nombre nuevo es limpio. Limpio como un expediente quemado."
    kn "Me voy a dormir a una tienda de lona con olor a caballo, y el cuerpo reza, y la voz de Eberardo, que ya es un susurro, dice {i}no{/i}, y yo le digo {i}cállate{/i}, y el cuerpo calla, y el pozo, por una noche, se calla también."

    return "a2_e6_1"
