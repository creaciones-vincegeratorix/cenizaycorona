################################################################################
## Escena 3.3 — La caída

label a0_e3_3:
    $ vn_current_scene = "a0_e3_3"
    $ save_name = _("Arco 0 · La caída")
    scene bg a0_e3_3 with fade

    "{i}La trampa. La soga alrededor del cuello. La capucha no me la ponen, me dejan la cara al aire, y eso es peor, porque puedo ver la luz, puedo ver el techo blanco, puedo ver el final de la sala, puedo ver la puerta por la que entré, y la puerta está cerrada.{/i}"

    "{i}Me ponen las manos a la espalda, me atan las muñecas, me bajan la vista. El médico me toma el pulso.{/i}"

    "{i}El corazón me late tan fuerte que creo que se me va a salir, que me lo voy a oír, y sin embargo no oigo nada, no oigo nada más que un zumbido: el mismo zumbido de siempre, el zumbido del fluorescente, el zumbido del tren, el zumbido del mundo, que no se ha enterado de nada.{/i}"

    show fg kazuki_moderno at center with dissolve

    "Director" "¿Listo?"

    k "No. Pero proceda."

    "{i}El director da una señal.{/i}"

    hide fg kazuki_moderno with dissolve

    "{i}Hay un clic. Un ruido mecánico, limpio, pequeño, como el de un bolígrafo. La trampa se abre. Caigo. La soga se tensa. Hay un sonido seco, un crujido, un chasquido interior, una cosa que se rompe en el cuello.{/i}"

    scene black with fade

    "{i}El mundo se vuelve negro, de golpe, como una luz que se apaga, como un expediente que se cierra, y ya no hay sala, ya no hay paredes, ya no hay luz, ya no hay cuerpo, ya no hay nada.{/i}"

    "{i}Y al mismo tiempo hay algo: hay un calor en el pecho, un calor que no es mío, un latido que no es mío, un golpeteo sordo, lento, profundo, como un tambor lejano.{/i}"

    "{i}El zumbido se ha ido, y en su lugar hay un ruido nuevo, un ruido de metal, un ruido de agua, un ruido de pasos, un ruido de ropa.{/i}"

    "{i}Y yo no entiendo, no entiendo nada, y sin embargo no tengo miedo, no tengo miedo, y eso es lo raro, que no tengo miedo, que solo tengo frío, un frío que no es el frío de la celda, un frío de quirófano, un frío de metal, un frío que viene de dentro.{/i}"

    "{i}Una voz que ya no sale de una boca, que sale de ninguna parte, que es solo un pensamiento.{/i}"

    kn "¿Qué es esto?"

    return
