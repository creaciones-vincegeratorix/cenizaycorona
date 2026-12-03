## Arco 1 — Capítulo 6, Escena 6.5: Final malo: Atrapado en casa (ruta de captura)

label a1_e6_5:
    $ vn_current_scene = "a1_e6_5"
    $ save_name = _("Arco 1 · Final malo: Atrapado en casa")
    scene bg a1_e6_5 with fade

    show fg duran at center with dissolve

    "{i}El cuerpo se queda en el umbral. El cuerpo duda. El cuerpo intenta la sonrisa, intenta la oración, intenta ser Eberardo una noche más. Las palabras salen negras. La lámpara de la cocina, dentro, parpadea sola.{/i}"

    "{i}Duran entra, con la lanza, sin prisa, porque los hombres honrados no tienen prisa. El cuerpo no corre. El cuerpo se deja atar. El cuerpo sube la escalera, entra en la casa, se sienta en la silla de la cabecera, en la cocina, y la casa se queda a oscuras, con la puerta abierta y la aldea mirando.{/i}"

    hide fg duran with dissolve
    show fg mara at center with dissolve

    kn "La casa se convierte en la celda. La higuera, en la ventana, se convierte en los barrotes. El altar de la virgen, con sus velas, se convierte en el único testigo."

    kn "Mara se sienta enfrente, con las manos vacías, y no habla. Elena está en la plaza, con Duran, y no entra. Luz está en la cama, debajo de la sábana, y no se mueve. La casa me tiene. La casa me ha tenido antes que la horca."

    "{i}Los días pasan. La guardia se releva. Old Marta pregunta. El vicario pregunta. El cuerpo responde con silencio, que es la respuesta que el cuerpo ha aprendido de mí. El cuerpo se lava las manos en la pila del patio, y el agua baja clara, y los guardias lo miran y se persignan.{/i}"

    "{i}El juicio se hace en la cocina, para no sacar al cuerpo de la casa. El vicario lee la sentencia. Duran la escucha. Mara la escucha.{/i}"

    "{i}La sentencia dice: la hoguera. La sentencia dice: que la casa no se queme, que la casa es de la Iglesia, que el cuerpo se queme en la plaza. A Mara le dan la casa y la viudez y la vergüenza. Mara recibe las tres cosas con las manos quietas.{/i}"

    hide fg mara with dissolve
    scene black with fade

    "{i}La ejecución no se muestra. Hay una puerta que se cierra. Hay una higuera que se mece. Hay una aldea que mira. Hay una niña que crece con una historia. Hay un fuego, que es un trámite, que se enciende, que se apaga.{/i}"

    kn "La casa me tuvo. La casa me tuvo como la casa tuvo a Luz: por dentro, sin que se viera desde la calle."

    kn "Anoto: la casa es el primer cuerpo en el que he estado y el último que he habitado. Anoto: la casa tiene una higuera. Anoto: la higuera da higos. Anoto: los higos se comen. Anoto: el expediente se cierra."

    return "final_malo_1"
