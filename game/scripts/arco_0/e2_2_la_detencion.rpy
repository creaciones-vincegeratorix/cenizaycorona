################################################################################
## Escena 2.2 — La detención, un apartamento en Kita, 2:40 a. m.

label a0_e2_2:
    $ vn_current_scene = "a0_e2_2"
    $ save_name = _("Arco 0 · La detención")
    scene bg a0_e2_2 with fade

    "{i}Un apartamento en Kita. 2:40 a. m.{/i}"

    "{i}Una cocina pequeña. Una mesa con dos sillas. Una tetera. Dos tazas. La luz amarilla de una lámpara de pie. La tele, apagada, refleja la habitación como un ojo muerto. En la pared, un calendario de una aseguradora, con un gatito.{/i}"

    "{i}La puerta se abre. Entran dos policías. Detrás, otros dos. El ruido de las botas. El ruido del mundo cayendo.{/i}"

    show fg kazuki_moderno at center with dissolve

    "Policía" "Tōdō Kazuki."

    k "Sí.{#detencion}"

    "Policía" "Queda usted detenido."

    "{i}El policía que habla es joven, de mi edad, con una cara de no querer estar ahí. El otro, el viejo, no me mira. Me mira el suelo, la tetera, el calendario del gatito, cualquier cosa menos yo.{/i}"

    "{i}Me atan las manos a la espalda, con una brusquedad que no es odio, es costumbre, es un trámite, y yo les digo \"¿puedo apagar la tetera?\", y se quedan mirándome, y el viejo se ríe por lo bajo, una risa que no es risa, y apaga la tetera.{/i}"

    "{i}El piloto rojo se apaga, y la cocina se queda a oscuras, y yo pienso, en ese momento, que la tetera va a enfriarse, que el agua se va a quedar ahí, que cuando vuelva va a estar fría, y esa idea me duele más que las manos, me duele más que la voz, me duele más que la puerta.{/i}"

    k "Por favor. No rompan nada. No hace falta que rompan nada."

    "Policía joven" "No vamos a romper nada."

    k "Gracias."

    "Policía viejo" "No nos dé las gracias. No se las vamos a dar."

    "{i}Me sacan al pasillo. Hay vecinos. Hay una puerta abierta, una rendija, una mirada. Hay una madre que coge a su hijo y lo mete dentro, y cierra la puerta con un golpe.{/i}"

    "{i}Y ese golpe es el veredicto, ese golpe es el juicio, ese golpe es la sentencia, y yo la recibo con la espalda, con las manos atadas, con la cabeza baja.{/i}"

    "{i}Me suben a un coche, y el coche huele a desinfectante y a cuero, y el motor arranca, y la ciudad pasa por la ventanilla como una película que ya he visto.{/i}"

    "{i}Y pienso que la ciudad es un trámite, que la ciudad es una fila, que yo he llegado al final de la fila, y que el final de la fila es una cocina, un pasillo, un coche, una celda, y que todos los trámites del mundo conducen a una celda, al final.{/i}"

    hide fg kazuki_moderno with dissolve

    "{i}El coche se aleja y se pierde entre los farolillos. La ciudad sigue. Los farolillos siguen. El tren de las siete y cuarenta y dos sigue pasando, vacío de mí.{/i}"

    return
