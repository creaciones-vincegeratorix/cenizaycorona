################################################################################
## Escena 4.3 — El altar de la transposición, mismo alba

label a6b_e4_3:
    $ vn_current_scene = "a6b_e4_3"
    $ save_name = _("Arco 6b · El altar de la transposición")
    scene bg a6b_e4_3 with fade

    "{i}Debajo del trono, una cripta. El círculo de oro y sangre. Veyra está ya allí: ha bajado por otra escalera, con el bastón de hierro y un libro sin cubierta. Junto al círculo, seis velas negras.{/i}"

    show fg ren at center with dissolve

    veyra "{i}(sin volverse){/i} No me digas qué ha pasado."

    ren "{i}(con la voz rota){/i} Kadee."

    veyra "{i}(cerrando el libro){/i} Entonces ya lo sabes. El precio no es una advertencia: es una factura."

    ren "¿Puede romper el círculo?"

    veyra "Puedo. Pero el círculo está atado a él. Si lo rompo, él puede huir, y si huye, vuelve. Si lo rompo de la manera en que se rompe, se queda."

    ren "¿Y usted?"

    veyra "{i}(con una sonrisa que no es una sonrisa){/i} Yo soy la manera."

    "{i}Se mete en el círculo. Coge las seis velas. Las apaga una a una, con los dedos, sin quemarse: la magia del primer héroe, la misma que la de Ren, pero al revés: ella no detiene el tiempo, lo entrega. Lo entrega todo de una vez.{/i}"

    veyra "{i}(con la voz que se le apaga){/i} No está mal para un trámite. No está mal para una vieja."

    ren "{i}(gritando){/i} ¡Veyra! ¡Veyra!"

    veyra "{i}(sin volverse, con la última vela){/i} Corre, niño. La puerta está abierta. La puerta siempre está abierta para los que no se quedan a mirar."

    "{i}Apaga la última vela. El círculo se rompe. La luz sube por la cripta, blanca, quemando el oro, quemando la sangre.{/i}"

    "{i}Veyra no grita: se queda de pie, con el libro en la mano, y luego no queda nada. Ni ropa. Ni hueso. Ni ceniza. Solo el libro, que cae al suelo, abierto por la primera página: el hombre con la corona de espinas y el reloj en el pecho.{/i}"

    "{i}Ren coge el libro. Se lo mete en la mochila, junto al reloj. Sube la escalera de dos en dos. Liora lo espera arriba, con la espada, con los ojos de quien ha visto a otra vieja morir una vez.{/i}"

    hide fg ren with dissolve

    return
