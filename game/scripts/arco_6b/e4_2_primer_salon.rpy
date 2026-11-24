################################################################################
## Escena 4.2 — El primer salón, al alba

label a6b_e4_2:
    $ vn_current_scene = "a6b_e4_2"
    $ save_name = _("Arco 6b · El primer salón")
    scene bg a6b_e4_2 with fade

    "{i}La puerta del castillo se abre desde dentro: Romelia, con una llave robada a un capataz, y Borek, con cuarenta hombres. La corte se despierta. Los esclavos corren a las celdas. Los demonios de la guardia salen de los pasillos.{/i}"

    "{i}Liora entra por la escalera principal, con la espada corta y la capa de su hermano. Ren entra detrás, con el reloj. Kaede entra última, con la espada al costado, la cicatriz al aire.{/i}"

    show fg sera_demonio at right with dissolve

    "{i}Sera baja del trono. No dice nada. No hace falta.{/i}"

    "{i}Las dos se miran. Se conocen. No se conocen. Kaede ha matado demonios durante seis años; Sera fue humana y ahora no lo es del todo. Las dos saben cómo se mueve la otra.{/i}"

    kadee "{i}(con la voz baja){/i} Tú eres la espada."

    sera "{i}(con la voz rota){/i} Y tú eres la que se interpone."

    kadee "Es mi trabajo."

    sera "El mío también."

    "{i}Se lanzan. El ruido de las espadas es un ruido de metal frío, seco, sin música. No lo describimos entero: solo los finales de los movimientos. Kaede es mejor. Sera es más rápida. Las dos lo saben.{/i}"

    "{i}En un cruce, Sera abre una vía en el brazo de Kaede. Kaede no retrocede. Entra, se acerca, le pone la espada en el cuello a Sera.{/i}"

    "{i}Sera podría cortarle la yugular. No lo hace. Mira a Kaede, a la cicatriz, a la boca, a las manos. Algo se le mueve en la cara.{/i}"

    sera "{i}(bajo){/i} Eres como yo."

    kadee "No. Yo no me quedé."

    "{i}Y entonces Ren grita. Un demonio de la guardia, un error, una lanza perdida, un segundo. Kaede se gira. La lanza le entra por la espalda, baja, delante.{/i}"

    "{i}No grita. Se lleva la mano a la herida. Mira a Ren. Mira la lanza. Mira a Sera.{/i}"

    kadee "{i}(con la voz que se le apaga){/i} Llegué tarde."

    show fg ren at left with dissolve

    "{i}Cae. Ren la coge. El tiempo se detiene: Ren abre el reloj, gira la corona, rebobina. La lanza sale, la herida se cierra, la sangre vuelve. Pero Kaede no se levanta.{/i}"

    "{i}Lo vuelve a intentar. Otra vez. Otra vez. La nariz de Ren sangra, el oído, los ojos. Kaede no se levanta. Hay cosas que el tiempo no rebobina: la muerte es una de ellas. O él no sabe. O no quiere.{/i}"

    ren "{i}(gritando, con el reloj en la mano, con la sangre en la cara){/i} ¡Levántate! ¡Levántate! ¡Levántate!"

    "{i}Kaede lo mira. Sonríe, con la boca llena de sangre.{/i}"

    kadee "No. No puedes. No puedes arreglarlo todo. Eso es lo que te vine a decir. No puedes arreglarlo todo."

    "{i}Cierra los ojos. Ren la sostiene. El tiempo sigue detenido. A su alrededor, la corte está quieta. Sera está quieta, con la espada en la mano, mirando. No se mueve. No se atreve. Por primera vez en años, Sera no sabe qué hacer.{/i}"

    "{i}El tiempo vuelve. El ruido entra de golpe. Ren se queda de rodillas, con el cuerpo de Kaede. No llora: grita. Un grito corto, roto, que no es de héroe: es de niño.{/i}"

    "{i}Sera se acerca. Se arrodilla. Le coge la mano a Kaede, le cierra los ojos. Mira a Ren.{/i}"

    sera "{i}(con la voz que no le sale){/i} Lo siento. Lo siento. Lo siento."

    ren "{i}(sin mirarla){/i} No. No me perdonen. No me lo perdonen."

    hide fg sera_demonio with dissolve

    "{i}Se levanta. El reloj en la mano. La marca en la palma sangra. Sube la escalera, hacia el trono. Liora lo sigue, con la espada, con la cara de quien ya ha enterrado demasiados.{/i}"

    hide fg ren with dissolve

    return
