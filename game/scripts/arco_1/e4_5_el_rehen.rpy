## Arco 1 — Capítulo 4, Escena 4.5: El rehén

label a1_e4_5:
    $ vn_current_scene = "a1_e4_5"
    $ save_name = _("Arco 1 · El rehén")
    $ vn_rehen_elena = True
    scene bg a1_e4_5 with fade

    show fg elena at right with dissolve
    show fg mara at left with dissolve

    "{i}El cuerpo sale al patio. Elena ya está a caballo. El cuerpo coge la rienda. Mara sale a la puerta, con el delantal en la mano.{/i}"

    elena "Suéltame."

    ke "Si vas, tu madre se queda sola conmigo. Si vas, no vuelves."

    elena "...Entonces mátame también. Como a Luz."

    "{i}Mara da un paso. Mara está a tres varas. Mara no tiene nada en las manos. Mara dice:{/i}"

    mara "Suéltala."

    kn "El cuerpo aprieta la rienda. El caballo se encabrita. Elena no se mueve, no grita, no llora. Elena mira al cuerpo con un odio limpio, de los que no se manchan."

    kn "El viejo expediente se abre otra vez. El cuerpo calcula: una rehén, un caballo, una madre. El cuerpo calcula: una aldea, una campana, un capitán."

    kn "El cuerpo calcula mal, porque el cuerpo no calcula, calcula el viejo expediente, y el viejo expediente siempre calcula mal cuando hay una madre delante."

    "{i}Se oyen pasos en la calle. Un vecino. Dos. La campana de la parroquia, que alguien ha tocado. Mara se queda en la puerta, con las manos vacías. Elena baja del caballo, sola, sin que el cuerpo la suelte, como si el cuerpo hubiera olvidado que la tiene.{/i}"

    hide fg mara with dissolve
    hide fg elena with dissolve
    return "a1_e5_1"
