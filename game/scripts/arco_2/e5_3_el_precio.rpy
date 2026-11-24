## Arco 2 · Escena 5.3 — Decisión: el precio

label a2_e5_3:
    $ vn_current_scene = "a2_e5_3"
    $ save_name = _("Arco 2 · Decisión: el precio")
    scene bg a2_e5_3 with fade

    "{i}La habitación de huéspedes. Las monedas sobre la manta. El espejo. El cuerpo, temblando un poco.{/i}"
    show fg eberardo_poseido at center with dissolve
    kn "Tengo tres caminos, que es lo que tiene la vida cuando no tienes ninguna: tres. Venderse al noble es un techo y una escolta y una guerra, y la guerra es un pozo de maná ajeno, un pozo de heridos, un pozo que se llena solo."
    kn "Robar es una bolsa y un testigo y una soga. Huir al sur es un camino, un barco, un mar, y el mar es el único sitio donde una cara no vale nada."

    menu:
        kn "Tres caminos. Ninguno limpio."

        "Venderse al Barón Vess, como sanador de campaña.":
            return "a2_e5_4"

        "Robar. Al gremio, al mercader, a un templo.":
            return "a2_e5_5"

        "Huir al sur, solo, por el camino de las salinas.":
            return "a2_e5_6"
