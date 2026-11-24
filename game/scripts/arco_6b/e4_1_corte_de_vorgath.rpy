################################################################################
## Escena 4.1 — La corte de Vorgath, Rikarisu, misma noche

label a6b_e4_1:
    $ vn_current_scene = "a6b_e4_1"
    $ save_name = _("Arco 6b · La corte de Vorgath")
    scene bg a6b_e4_1 with fade

    "{i}El castillo por dentro: columnas de obsidiana, escaleras que suben y bajan al mismo sitio, un techo que es un cielo pintado de rojo.{/i}"

    "{i}En el salón del trono, la mesa larga, los esclavos arrodillados, el vino. Y Vorgath, en el trono, con Sera a su lado.{/i}"

    show fg kazuki_en_vorgath at left with dissolve
    show fg sera_demonio at right with dissolve

    kv "Sabía que vendrías. Lo supe en cuanto el espejo se abrió y te vi: un niño con un reloj y la cara de quien no ha dormido."

    kv "He leído suficientes manuales. El héroe siempre viene. El héroe siempre llega tarde. El héroe siempre paga. Es la única parte que no cambia."

    kv "No tengo miedo. El miedo es de quien tiene algo que perder. Yo ya lo perdí todo, y lo perdí por adelantado, que es la única ventaja de ser un monstruo: no te sorprende nada."

    kv "Vorgath, este cuerpo, esta corte, este trono: todo es un trámite. Los trámites no se temen: se firman."

    kv "Sera está a mi lado. Me pregunta que por qué no huyo. Le digo que no hay a dónde. Le digo que ya ocupé el cuerpo de un dios menor y que no hay oficina más grande. Se ríe. Sera se ríe poco; cuando se ríe, es verdad."

    sera "El niño te va a matar."

    kv "Sí."

    sera "¿Y no haces nada?"

    kv "Hago lo que hago: preparar la mesa. Que beban. Que coman. Nadie sale de mi mesa con hambre."

    sera "{i}(con la voz baja){/i} A mí sí me diste de comer. Me diste de comer y no me preguntaste nada."

    kv "{i}(sin mirarla){/i} No te lo agradezcas. No me gusta que me lo agradezcan."

    sera "No te lo agradezco. Solo lo cuento."

    "{i}Pasa a la mesa, sirve vino a los esclavos. Los esclavos beben. No hablan. Detrás del trono, un círculo de transposición, dibujado con oro en polvo y con sangre.{/i}"

    kv "{i}El mismo círculo que me trajo a mí, pero al revés: no para traer, para arrancar. Para arrancarte el alma, héroe, y meter la mía en tu cuerpo de niño.{/i}"

    kv "{i}Es la última jugada. Si funciona, el niño será yo. Si no funciona, seré yo de todas formas, pero muerto. No pierdo nada. No tengo nada que perder. Esa es la mentira que me cuento.{/i}"

    kv "{i}(en voz alta, a los esclavos){/i} Mañana hay fiesta. Que duerman. Que coman. Que no hablen."

    "{i}Los esclavos obedecen. La corte se queda quieta. Sera afila la espada, con un gesto que ha repetido diez mil veces. El ruido de la piedra es lo único que se oye.{/i}"

    sera "{i}(sin levantar la vista){/i} ¿Me quieres?"

    kv "No. Te acostumbré. Es distinto."

    sera "{i}(sonriendo, sin alegría){/i} Eso es lo que me temía."

    "{i}Se queda dormida en la silla, con la espada en las rodillas. Kazuki la mira un momento. Le quita la capa y se la echa encima.{/i}"

    "{i}Es un gesto pequeño, automático, de oficinista: cuando el trámite se alarga, se tapa a la gente. No es ternura. Él lo sabe. Lo sabe y lo hace. Eso es lo peor.{/i}"

    hide fg kazuki_en_vorgath with dissolve
    hide fg sera_demonio with dissolve

    return
