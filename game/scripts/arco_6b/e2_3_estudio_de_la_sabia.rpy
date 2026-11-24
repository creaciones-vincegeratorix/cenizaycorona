################################################################################
## Escena 2.3 — El estudio de la sabia, tarde

label a6b_e2_3:
    $ vn_current_scene = "a6b_e2_3"
    $ save_name = _("Arco 6b · El estudio de la sabia")
    scene bg a6b_e2_3 with fade

    "{i}Libros hasta el techo. Frascos de cosas que no tienen nombre. Un globo terráqueo con los cinco continentes, y una mancha de tinta en el océano: \"aquí no se navega\". Veyra, con el bastón de hierro, lee un libro que no tiene cubierta.{/i}"

    show fg ren at center with dissolve

    veyra "Siéntate. No toques nada. Todo muerde."

    ren "{i}(sentándose en el borde de la silla){/i} Usted es la que sabe. La que conoce la magia del tiempo."

    veyra "La que conoce el precio. Que es distinto."

    ren "¿Por qué está prohibida?"

    veyra "Porque los dioses la prohibieron. Y los dioses la prohibieron porque el primer héroe la usó. Y el primer héroe la usó porque estaba perdiendo."

    veyra "Y cuando estás perdiendo, la usas. Y cuando la usas, ganas. Y cuando ganas, te has quedado sin nada con que recordar la victoria."

    ren "{i}(con la voz temblando){/i} ¿Cuánto cuesta?"

    veyra "Un recuerdo por segundo. Un segundo de tu vida por cada segundo que detienes. No es un trueque justo: es un préstamo. El tiempo siempre cobra. Y no cobra en años: cobra en lo que te hace ser tú."

    ren "Entonces... si sigo usándola..."

    veyra "Olvidarás el sabor de la comida. El rostro de tu madre. Tu nombre. Y al final, olvidarás que estás peleando. Y entonces serás un héroe perfecto: un reloj sin dueño."

    ren "{i}(bajando la cabeza){/i} ¿Puedo salvar a todos?"

    veyra "No. Puedes elegir a quién no salvar. Esa es la única decisión que te queda."

    ren "No quiero esa decisión."

    veyra "Nadie la quiere. Por eso los héroes lloran en los cuentos. En la vida, no lloran: cuentan."

    "{i}Le tiende el libro sin cubierta. En la primera página, una ilustración: un hombre con una corona de espinas y un reloj en el pecho, rodeado de nombres.{/i}"

    "{i}Debajo, una frase: \"El primer héroe detuvo el tiempo. El tiempo lo detuvo a él.\"{/i}"

    veyra "Léelo. No lo creas. Los cuentos mienten; los libros también, pero mienten mejor."

    hide fg ren with dissolve

    return
