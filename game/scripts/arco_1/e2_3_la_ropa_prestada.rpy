## Arco 1 — Capítulo 2, Escena 2.3: La ropa prestada

label a1_e2_3:
    $ vn_current_scene = "a1_e2_3"
    $ save_name = _("Arco 1 · La ropa prestada")
    scene bg a1_e2_3 with fade

    "{i}El cuerpo se desviste. Yo observo el inventario. La sotana negra, pesada, que huele a incienso y a sudor seco. El rosario de madera, con las cuentas pulidas por otros dedos. El anillo de la Iglesia, que aprieta. El cinturón con la bolsa de sales.{/i}"

    "{i}Los zapatos de cuero, con la suela gastada por los talones de otro. Me pruebo el traje pieza a pieza, como un empleado que se prueba un uniforme nuevo antes de un primer día.{/i}"

    kn "Inventario del traje prestado: una sotana, un rosario, un anillo, unas sales, unos zapatos. Inventario del cargo: sacerdote sanador, marido, padre."

    kn "Inventario de los hábitos: reza en voz alta, canta en la mesa, come la corteza, duerme a la izquierda, se cruza al pasar por la ermita. Inventario de las deudas: el diezmo, la vaca, el vecino."

    kn "Inventario de los afectos: Mara, Elena, Luz. Inventario de los afectos: los míos, ninguno. Nota: el traje está usado; las costuras están marcadas por otra anatomía. Nota: el traje tiene un inquilino. Nota: el inquilino no paga alquiler."

    show fg eberardo_poseido at center with dissolve

    "{i}El cuerpo se sienta en la cama. El cuerpo se persigna. La voz de la letanía sale sola, en la lengua que no sé, y la lámpara parpadea.{/i}"

    "{i}Por un instante, la llama se inclina hacia adentro, hacia la palma del cuerpo, como una planta que busca agua, y la mecha se pone negra. El cuerpo abre la mano; la llama vuelve a ser normal. Nadie lo ha visto. Solo yo, que no tengo ojos para ver y los uso de otro.{/i}"

    kn "Anoto: la lámpara se inclina. Anoto: la mecha se quema. Anoto: el cuerpo reza bien, pero la oración sale al revés, como una moneda que cae de canto."

    kn "Anoto: si rezo, algo se tuerce. Anoto: si no rezo, el cuerpo reza solo. Anoto: no hay opción limpia. Los trámites sucios se pagan en sucio."

    hide fg eberardo_poseido with dissolve

    "{i}El cuerpo apaga la lámpara. El cuerpo se duerme; yo no. El cuerpo se duerme como un hombre, y yo me quedo despierto en la oscuridad de sus párpados, haciendo inventario de la casa a la que vamos: Liria, la higuera, la mesa, las camas, la niña de ocho años.{/i}"

    "{i}La niña de ocho años se llama Luz. Luz, como la luz de la lámpara que se tuerce. Luz, como la luz que se apaga.{/i}"

    return "a1_e2_5"
