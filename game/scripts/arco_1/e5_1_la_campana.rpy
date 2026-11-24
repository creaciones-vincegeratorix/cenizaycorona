## Arco 1 — Capítulo 5, Escena 5.1: La campana

label a1_e5_1:
    $ vn_current_scene = "a1_e5_1"
    $ save_name = _("Arco 1 · La campana")
    scene bg a1_e5_1 with fade

    "{i}La campana de la parroquia se ha tocado. La aldea se ha despertado. En la plaza, junto al pozo, hay vecinos con azadones, con horcas, con perros.{/i}"

    "{i}Old Marta, la alcaldesa, una anciana que lleva el peso del pueblo como un saco de patatas, está delante. El capitán Duran está a caballo, con dos hombres de la guardia. La casa del cura está cerrada por dentro.{/i}"

    show fg duran at center with dissolve

    duran "¡Padre Eberardo! ¡Abra la puerta!"

    hide fg duran with dissolve
    show fg mara at center with dissolve

    "{i}Dentro, el cuerpo está de pie en la cocina. Mara está sentada, con la corona de papel rota en las manos. El cuerpo mira la puerta. El cuerpo mira la ventana. El cuerpo mira la higuera. El cuerpo mira a Mara. Mara no levanta la cabeza.{/i}"

    kn "Afuera, la aldea. Adentro, la casa. En medio, el cuerpo, que es mío, y la voz de Eberardo, que es de él, y el viejo expediente, que es mío. Negocio con los reflejos. Negocio con el inquilino."

    eb_int "Confiesa. Pide perdón. La Madre perdona."

    kn "Le contesto con la mente: la Madre no me conoce. Le contesto: yo ya me he confesado una vez, en un pasillo, ante un hombre con una aguja, y no me perdonaron."

    kn "Le contesto: tú reza, yo trato. La voz se apaga, ofendida, y el cuerpo se queda con las manos quietas, esperando órdenes."

    "{i}El cuerpo se sienta junto a Mara. El cuerpo le quita la corona de papel de las manos, con cuidado, y la guarda en la bolsa de la sotana. Mara no se resiste. Mara ya no se resiste a nada.{/i}"

    ke "{i}(bajito){/i} Mara. Voy a salir. No me sigas."

    mara "...¿Qué le hiciste?"

    ke "...Lo que hice, lo hice."

    "{i}Mara levanta por fin la cara. Mara tiene los ojos secos. Mara dice:{/i}"

    mara "Entonces vete. Y no vuelvas a decir mi nombre."

    kn "Mara me perdona con el desprecio. Mara me echa con la puerta. Mara se queda con la corona rota, que le he robado. Mara se queda con la casa, con la mesa, con la cama fría de la niña. Mara se queda, y eso es peor que morirse: Mara se queda."

    hide fg mara with dissolve
    return
