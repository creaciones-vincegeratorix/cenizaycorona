label a4_e1_6:
    $ vn_current_scene = "a4_e1_6"
    $ save_name = _("Arco 4 · El peldaño dieciséis")

    if vn_a4_noche_juntos:
        scene black with fade
        "{i}A partir de aquí lo que ocurre entre ellos no se narra. La noche es una tela. Se oyen cosas: una espada que se desenvaina despacio, una risa que se corta, un silencio que no es silencio sino respiración, y después un grito breve, no de dolor, de algo parecido a un alivio que da asco.{/i}"
        "{i}La cámara se queda fuera. Los Ojos Demoníacos, que lo ven todo, se cierran solos, como una cortesía del cuerpo.{/i}"

    scene bg a4_e1_6 with fade

    if vn_a4_noche_juntos:
        "{i}Cuando vuelve el amanecer, Sera duerme con la cabeza en el regazo de Kazuki, y Kazuki no la mueve, y no la mueve porque descubre que no sabe qué hacer con las manos, y eso es algo que no le ocurría desde la vida anterior.{/i}"
    else:
        "{i}Cuando vuelve el amanecer, la hoguera ya es solo ceniza blanca. Sera duerme apoyada contra una piedra, a unos pasos de distancia, y Kazuki descubre que tampoco sabe qué hacer con las manos vacías.{/i}"

    show fg eberardo_poseido at left with dissolve

    "{i}En voz baja, sin dirigirse a nadie, dejo salir las palabras al aire frío.{/i}"

    ke "En el mundo anterior yo era un monstruo con horario. Me levantaba, trabajaba, cometía un crimen, me encerraban, me ejecutaban. Aquí no hay horario. Aquí el crimen es un oficio y la ejecución es un banquete."

    ke "Pensé que al venir me volvería más libre. Me he vuelto más ocupado. La libertad es una manera de decir que nadie te dice qué hacer; el poder es una manera de decir que eres tú quien lo dice."

    ke "Yo no quiero libertad. Quiero poder. Y el poder, como el amor, es un trámite que solo se hace bien con otra persona."

    ke "Lo digo y me suena a mentira. Me suena a una de esas frases que dicen los que quieren justificar el cuerpo que tienen. Bien. Que suene. Ya no me queda nada que justificar."

    show fg sera at right with dissolve

    "{i}Sera se despierta. No se mueve de golpe, como las víctimas que despiertan; se mueve despacio, como una que vuelve de un sitio al que quiere volver.{/i}"

    "{i}Me mira. Yo no la miro. Miro el cráter, que ya se ve al norte: una herida en la tierra, negra, humeante, que respira.{/i}"

    sera "Ya se ve."

    ke "Ya se ve."

    sera "¿Qué hay allí?"

    ke "El que manda. El que guarda el secreto. El que se aburre."

    sera "¿Y tú qué vas a hacer?"

    ke "Voy a entretenerlo."

    "{i}Nos levantamos. Caminamos. La fila nos deja pasar. Ya no somos forasteros. Somos dos demonios que suben, dos hilos que tiran del hilo de la fila.{/i}"

    "{i}El cráter crece. Y yo, que fui un oficinista que archivaba crímenes, ahora voy a archivar un señor demonio.{/i}"

    hide fg sera with dissolve
    hide fg eberardo_poseido with dissolve

    return "a4_e2_1"
