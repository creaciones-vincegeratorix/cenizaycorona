################################################################################
## Escena 4.5 — El trono, la pelea, mediodía

label a6b_e4_5:
    $ vn_current_scene = "a6b_e4_5"
    $ save_name = _("Arco 6b · El trono, la pelea")
    scene bg a6b_e4_5 with fade

    show fg kazuki_en_vorgath at right with dissolve
    show fg ren at left with dissolve

    "{i}Kazuki suelta la mano de Sera. Se levanta. Se quita la capa. Debajo, la piel grisácea de Vorgath, llena de cicatrices de corazones devorados: las bocas pequeñas que se abren y cierran bajo la piel, respirando.{/i}"

    "{i}El cuerpo de un monstruo que ha comido otros monstruos.{/i}"

    kv "{i}(con la voz de oficina, seca){/i} Puedes devolver el tiempo. Puedes rebobinar. Puedes detenerme nueve segundos, doce, veinte, lo que hayas aprendido. Pero yo tengo algo que tú no tienes."

    ren "¿Qué?"

    kv "Ya he muerto. Ya he pagado. Tú estás pagando ahora, y cada vez que detienes el tiempo, pagas. Yo no pago nada: ya está pagado. Esa es la única ventaja de estar vacío."

    "{i}Se lanza. No con la fuerza de un demonio: con la precisión de un oficinista. Golpea donde duele. Rompe el ritmo. Conoce el trámite.{/i}"

    "{i}Ren detiene el tiempo. Nueve segundos. Se mueve, golpea, abre una vía en el brazo de Kazuki. Kazuki no se inmuta: el brazo se cierra, la piel se recompone, las bocas cantan.{/i}"

    "{i}Ren detiene el tiempo otra vez. Doce segundos. Otra vez. Quince. Cada vez, la nariz le sangra, el oído, los ojos.{/i}"

    "{i}Cada vez, pierde algo: el sabor del pan, el olor de la lluvia, el rostro de su madre, el nombre de su calle. Cada vez, Kazuki se acerca más.{/i}"

    kv "{i}(moviéndose en el tiempo detenido, con la voz que llega a ratos){/i} ¿Lo ves? Cada vez que me detienes, te detienes tú. ¿Quién es el héroe? ¿Quién es el monstruo? La única diferencia es que tú todavía lo crees."

    "{i}Ren lo intenta otra vez. Veinte segundos. El cuerpo de Kazuki se rompe y se recompone. Las bocas cantan más alto. Ren cae de rodillas. La marca del reloj le quema la palma.{/i}"

    "{i}Liora entra, golpea a Kazuki por la espalda; Kazuki la aparta con un gesto, sin mirarla, como aparta un papel.{/i}"

    ren "{i}(con la voz rota, mirando el reloj){/i} No puedo. No puedo. No puedo."

    "{i}Y entonces lo entiende. No es un botón. No es un truco. Es una deuda. Y la deuda se paga. No se cobra.{/i}"

    "{i}Ren abre el reloj hasta el tope. Hasta el fondo. Gira la corona. No detiene el tiempo: lo da. Lo da todo. Cada segundo que le queda, lo entrega.{/i}"

    "{i}El aire se vuelve espeso, dorado, viejo. Las columnas envejecen. El polvo cae hacia arriba. La corte se queda quieta, no por el tiempo: por la gravedad de lo que está pasando.{/i}"

    "{i}Kazuki se queda quieto. No puede moverse. No porque el tiempo esté detenido: porque el tiempo ha pasado. Ha pasado por encima de él.{/i}"

    "{i}Sus cicatrices se cierran. Las bocas dejan de cantar. El cuerpo de Vorgath, que había comido demonios, se queda vacío, solo, viejo, humano, cansado.{/i}"

    k "{i}(con la voz que se le apaga, sin demonio, sin oficina, solo un hombre){/i} Oh. Oh. Ya veo."

    "{i}Ren se levanta. La espada de Kaede está en el suelo, junto al trono. La coge. No la sostiene bien: la sostiene con las dos manos, como la sostuvo la primera noche, torpe, mala, y sin embargo la sostiene.{/i}"

    ren "{i}(con la voz rota){/i} No te voy a dar un discurso. No tengo discursos. Solo tengo esto."

    k "{i}(sonriendo, sin alegría, mirando la espada){/i} Eso es lo que me temía. Que no me dieras un discurso. Que me lo dieras todo de una vez."

    "{i}Ren golpea. No es un golpe de espadachín: es un golpe de niño, torpe, con todo el peso. La espada entra. Kazuki no se mueve. No se defiende. Se queda de pie, con la espada en el cuerpo, mirando a Ren.{/i}"

    k "{i}(con la última voz, que ya no es de nadie){/i} Llegué tarde. Llegué tarde. Llegué tarde."

    hide fg kazuki_en_vorgath with dissolve

    "{i}Cae. El cuerpo de Vorgath toca el suelo. Las bocas de las cicatrices se cierran. El silencio entra.{/i}"

    "{i}El reloj de Ren se apaga: la marca de la palma se apaga, la aguja deja de girar, el tic-tac, que nunca se oía, se oye una última vez y se calla.{/i}"

    "{i}Ren se queda de rodillas, con la espada en la mano. No la suelta. No puede. La mano se le ha quedado así.{/i}"

    hide fg ren with dissolve

    return
