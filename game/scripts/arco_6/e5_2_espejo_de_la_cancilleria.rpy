################################################################################
## Escena 5.2 — El espejo de la Cancillería

label a6_e5_2:
    $ vn_current_scene = "a6_e5_2"
    $ save_name = _("Arco 6 · El espejo de la Cancillería")
    scene bg a6_e5_2 with fade

    "{i}Hay un espejo en la Cancillería que Kazuki evita hace dos siglos. Hoy se planta delante.{/i}"

    show fg kazuki_en_vorgath at center with dissolve

    "{i}No devuelve la cara de Eberardo. No devuelve la cara de Vorgath.{/i}"

    "{i}Devuelve una cosa enorme, vieja por dentro aunque no por fuera, con la mirada de un hombre que hizo la compra una vez y le salió mal la cuenta y la sigue pagando.{/i}"

    kn "Ahí está. Ahí está el trámite."

    "{i}Se persigna. Sin querer. El cuerpo insiste.{/i}"

    hide fg kazuki_en_vorgath with dissolve

    return
