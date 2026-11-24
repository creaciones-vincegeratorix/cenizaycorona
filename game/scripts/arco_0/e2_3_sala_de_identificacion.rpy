################################################################################
## Escena 2.3 — La comisaría, sala de identificación, 4:00 a. m.

label a0_e2_3:
    $ vn_current_scene = "a0_e2_3"
    $ save_name = _("Arco 0 · Sala de identificación")
    scene bg a0_e2_3 with fade

    "{i}La comisaría, sala de identificación. 4:00 a. m.{/i}"

    "{i}Una sala con una mesa metálica y una cámara de fotos. La luz es dura, blanca, sin sombras. Me sientan. Me fotografían. Me toman las huellas.{/i}"

    "{i}El policía que me toma las huellas tiene las manos grandes, callosas, de obrero. No habla. Sube la manga de mi camisa con cuidado, como si me desvistiera. Me tira de los dedos. Me impregna la tinta. Me estampa el papel.{/i}"

    "{i}Es un trabajo manual, minucioso, antiguo, de hace cien años, y sin embargo es moderno, es limpio, es eficaz, y yo miro cómo mi dedo, mi huella, mi dibujo, pasa al papel.{/i}"

    "{i}Pienso que esa es la primera copia de mí que se hace, y que esa copia va a durar más que yo, que esa copia se va a quedar en el archivo cuando yo ya no esté, y que el archivo no me va a echar de menos, el archivo no echa de menos a nadie, el archivo es limpio.{/i}"

    show fg kazuki_moderno at center with dissolve

    "Policía de huellas" "Mire a la cámara."

    "{i}Kazuki mira.{/i}"

    "Policía de huellas" "No sonría."

    k "No estoy sonriendo."

    "{i}El policía baja la cámara y lo mira de frente, por primera vez.{/i}"

    "Policía de huellas" "Tú sí que eres raro. La mayoría llora. La mayoría se mea. La mayoría pide a su madre. Tú te pones a mirar la cámara."

    k "¿Y qué quiere que haga?"

    "{i}Se queda callado, y en ese silencio hay una cosa, un temblor, una duda, una pregunta que no se atreve a hacer, y luego la hace, muy bajo, casi sin voz.{/i}"

    "Policía de huellas" "¿Por qué?"

    "{i}Un largo silencio.{/i}"

    k "¿Por qué qué?"

    "{i}El policía se levanta, deja la cámara y se va, sin despedirse, con la espalda rígida, con la mano en la puerta.{/i}"

    "{i}No me responde. No me va a responder. Nadie me va a responder nunca. La cámara queda sobre la mesa, con mi foto esperando, con mi cara esperando, con mis ojos mirando a un punto del papel, y el papel no dice nada, el papel nunca dice nada, y eso es lo que me gusta del papel.{/i}"

    hide fg kazuki_moderno with dissolve

    "{i}La fotografía aún no se ha revelado del todo. La imagen sale despacio, química, gris sobre gris, hasta que se ve la cara. Es una cara normal.{/i}"

    "{i}Esa es la parte que asusta: es una cara normal, la cara de un oficinista de veintisiete años, la cara que se sienta en el tren de las siete y cuarenta y dos, la cara que dice \"un momentito\", la cara que no dice nada, la cara que es un trámite.{/i}"

    "{i}Y detrás de esa cara hay una cocina, un pasillo, una tetera, un calendario con un gatito, una cifra, cinco, cinco, cinco.{/i}"

    return
