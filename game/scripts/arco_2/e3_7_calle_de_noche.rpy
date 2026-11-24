## Arco 2 · Escena 3.7 — Cierre: la calle, de noche

label a2_e3_7:
    $ vn_current_scene = "a2_e3_7"
    $ save_name = _("Arco 2 · Cierre: la calle, de noche")
    scene bg a2_e3_7 with fade

    "{i}Las calles de Ashwick con las antorchas. El olor a fritanga y a orín. Un grupo de guardias que pasa, con una antorcha y un perro.{/i}"
    show fg eberardo_poseido at center with dissolve
    kn "Ashwick de noche es otra ciudad. De día vende, de noche cobra. Las antorchas son de los mercaderes, que pagan el aceite para que no les roben, y los guardias son de los mercaderes, que pagan el vino para que no los maten."
    kn "Todo el mundo cobra y todo el mundo paga, y el que no paga es porque aún no le han puesto precio. Yo vuelvo a la posada con la ficha de cobre y el nombre de Tomás y la cara de Eberardo, y los tres pesan lo mismo: nada."
    kn "Mañana hay caravana o hay gremio o hay un monstruo C en las salinas. Mañana hay sur. Mañana hay mar. Mañana, que es la palabra favorita de los que no tienen hoy."

    return "a2_e4_1"
