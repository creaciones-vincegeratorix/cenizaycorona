## Arco 6c — Capítulo 5 — Escena 5.1: Epílogo

label a6c_e5_1:

    $ vn_current_scene = "a6c_e5_1"
    $ save_name = _("Arco 6c · La que firma")
    scene bg a6c_e5_1 with fade

    "{i}Ashwick, seis meses después. La ciudad fronteriza ha vuelto a ser lo que era: un mercado de esclavos que ya no vende esclavos, un gremio de aventureros que ya no caza demonios, un puente por donde pasan carretas con grano y con cartas.{/i}"

    "{i}La comisión mixta tiene una oficina en el segundo piso de una casa de alquiler. La oficina tiene una mesa, dos sillas, un archivador y una ventana que da a la calle. La ventana siempre tiene la persiana bajada a medias, porque la luz molesta.{/i}"

    show fg sera at center with dissolve

    "{i}Sera trabaja allí. No es la presidenta: es la que firma. Firma los papeles de la comisión, los intercambios, las fronteras, las quejas. Firma con una pluma de cuervo, con la mano que tiembla.{/i}"

    "{i}Ha aprendido a firmar con la mano quieta: se apoya el codo en la mesa y espera a que el temblor pase. A veces pasa. A veces no.{/i}"

    sera "{i}(Para sí) La paz es un trámite. No cura. No devuelve. No explica. La paz es una oficina con la persiana bajada y una pila de papeles que no baja nunca.{/i}"

    sera "{i}Firmo. Firmé. Firmaré. No hay ganadores. Hay una mesa y una mano y un nombre que no es el mío.{/i}"

    "{i}Un día, una mujer del valle entra en la oficina. Es la mujer de la marca de azote, la que miró al héroe en el paso. Trae una cesta con huevos. Los deja sobre la mesa. No dice nada.{/i}"

    "Mujer" "Son del valle. Ya se siembra."

    sera "No los quiero."

    "Mujer" "No son para usted. Son para la oficina."

    "{i}Se va. Sera mira los huevos. Los huevos no significan nada. Los huevos son huevos. Se queda mirándolos un rato, y después los guarda en el archivador, entre dos cláusulas. No se los come. No los tira. Los archiva. Es lo que sabe hacer.{/i}"

    "{i}Otro día, va a Liria. El pueblo ha empezado a repoblarse: hay tres casas nuevas, un pozo abierto, un niño que juega en la ceniza. El niño la ve y se va corriendo.{/i}"

    "{i}Sera se queda en la puerta de la casa del sacerdote. La puerta ya no está: la quitaron para la firma. El agujero de la puerta es un rectángulo de sol.{/i}"

    "{i}Sera se sienta en el dintel, con las piernas fuera, y mira el valle. El valle es verde. El verde es un color que no perdona: crece sobre la ceniza como si nada.{/i}"

    sera "No sé por quién lloré. Todavía. A veces me despierto y la almohada está húmeda y no sé si es por él, por mí, por la niña que fui, por la que no me cogió la mano, por el mundo."

    sera "No lo sé. No lo sabré. Eso es lo que tiene llorar sin saber: no se puede firmar. No se puede archivar. Solo se puede dejar que pase."

    "{i}Se queda ahí, en el dintel, hasta que el sol baja. No reza. No llora. Solo está. El mundo sigue sin sentido: hay un niño que juega en la ceniza, hay una mujer que archiva huevos, hay una que firma con la mano que mató.{/i}"

    "{i}La paz no ha arreglado nada. La paz solo ha parado la sangre. Lo demás sigue igual: el hambre, el frío, el recuerdo, la mano que tiembla.{/i}"

    "{i}Fin de la guerra. No del todo: la guerra no se acaba nunca, solo se firma.{/i}"

    sera "Siguiente trámite."

    scene black with fade

    $ vn_cuerpo = "muerto"
    $ vn_aliada = "sera_muerte"
    $ vn_ruta = "paz"
    $ vn_humanos = "libres"
    $ vn_final_alcanzado = _("Final Canónico — Muerte y Paz")
    $ vn_final_video = "vid_a6c_heroe_muerte_paz"

    return "fin_historia"
