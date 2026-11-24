################################################################################
## Escena 1.4 — La plaza, tarde

label a6b_e1_4:
    $ vn_current_scene = "a6b_e1_4"
    $ save_name = _("Arco 6b · La plaza, tarde")
    scene bg a6b_e1_4 with fade

    "{i}La lluvia ha parado. La gente compra cintas. Los puestos de la Iglesia hacen caja. El círculo se limpia con agua y sal. La Sabia Olena no tiene tumba: el agujero negro se tapa con una losa nueva.{/i}"

    show fg ren at center with dissolve

    menu:
        "{i}El niño del círculo. Todos esperan una respuesta.{/i}"

        "Aceptar el nombre de héroe":
            $ vn_ren_acepto = True
            "{i}Ren se queda de pie frente a la piedra mojada, con el reloj apretado en la mano.{/i}"
            ren "No sé hacer nada. Pero me quedo."

        "Negarse y pedir volver a casa":
            $ vn_ren_acepto = False
            "{i}Ren niega con la cabeza y pide volver a casa. Sin decir una palabra, Liora le enseña el cuerpo de un condenado que la Inquisición arrojó al círculo.{/i}"
            "{i}Ren lo mira en silencio. Se queda de pie, con el reloj en la mano.{/i}"
            ren "No sé hacer nada. Pero me quedo."

    ren "{i}(mirando la losa nueva){/i} ¿Cuántos más?"

    veyra "Los que haga falta. Esa es la respuesta que no te gusta."

    ren "Entonces voy a cambiarla."

    veyra "{i}(con una sonrisa que no es una sonrisa){/i} Eso dicen todos. Por eso los enterramos."

    hide fg ren with dissolve

    "{i}Aya guarda las dos monedas de cobre. No las gasta. Las lleva en el bolsillo del pecho, donde las puede tocar sin mirar.{/i}"

    "{i}Esa noche, en el refugio, sueña con su aldea y con un reloj que gira solo. Cuando se despierta, el héroe ya es noticia en los puestos: \"El Niño del Tiempo\". \"La Esperanza de Milis\". \"El Fin de los Demonios\".{/i}"

    "{i}Aya no compra el periódico. Ya sabe cómo terminan las historias de héroes: con una lista.{/i}"

    return "a6b_e2_1"
