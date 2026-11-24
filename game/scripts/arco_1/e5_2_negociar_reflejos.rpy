## Arco 1 — Capítulo 5, Escena 5.2: Negociar con los reflejos

label a1_e5_2:
    $ vn_current_scene = "a1_e5_2"
    $ save_name = _("Arco 1 · Negociar con los reflejos")
    scene bg a1_e5_2 with fade

    "{i}El cuerpo se levanta. Las manos del cuerpo quieren hacer la cruz; las dejo un momento, para que el gesto se enfríe. Las piernas quieren correr al bosque; las corto.{/i}"

    "{i}La voz quiere rezar; le doy un minuto, para que la aldea oiga la oración por la ventana y se calme. Negocio: un Padrenuestro a cambio de tiempo. Una señal de la cruz a cambio de la escalera. Una cura a cambio de la llave del establo.{/i}"

    kn "El cuerpo tiene reservas. El cuerpo guarda magia en los pulmones, en las manos, en la garganta. La magia es de Eberardo, pero responde a mí: la invoco con la nota mental, y sale."

    kn "La invoco en el hombro, que me duele de tanto cargar; la luz sale, la costura negra se queda, el dolor se va. La invoco en un corte de la mano, hecho al lavar; la piel se cierra, la marca se queda."

    kn "Anoto: la magia es un préstamo. Anoto: el préstamo cobra intereses en negro. Anoto: si la uso mucho, la marca se me verá. Anoto: si la uso poco, no llego al valle."

    "{i}Duran golpea la puerta otra vez.{/i}"

    duran "¡Padre! ¡Le doy hasta diez!"

    marta "{i}(desde la plaza){/i} ¡Qué ha hecho con la niña! ¡Padre, qué ha hecho con la niña!"

    "{i}El cuerpo mira la ventana. La higuera. El tejado. El valle, al otro lado del bosque. Calculo: los hombres de Duran son cuatro; los vecinos son veinte; la ventana del desván da al tejado; el tejado da al patio trasero.{/i}"

    "{i}El patio trasero da al corral; el corral da al camino del molino; el camino del molino se pierde en el bosque; el bosque baja al valle; el valle lleva a la Zona de Conflicto.{/i}"

    "{i}Un trámite de cinco pasos. Cinco pasos. Las cinco niñas de mi vida pasada. Seis ahora. No. No pienses en eso. Piensa en el trámite.{/i}"

    eb_int "No corras. Si corres, eres culpable."

    kn "Le contesto: si no corro, soy culpable. Le contesto: la culpa no se mueve; la culpa me espera en el valle. Le contesto: el único trámite que me interesa es el de la ventana."

    show fg eberardo at center with dissolve

    "{i}El cuerpo se quita la sotana. Debajo lleva la camisa de lino, el pantalón de trabajo, el chaleco. El cuerpo se pone el sombrero de viaje, el de la carretera, el de antes. El cuerpo coge la bolsa de sales, el rosario, el anillo, el cuchillo de cocina.{/i}"

    "{i}El cuerpo se deja la corona de papel rota en la bolsa. El cuerpo se mira en el espejo de bronce de la entrada, y el espejo devuelve la cara de un hombre que huye.{/i}"

    hide fg eberardo with dissolve
    return
