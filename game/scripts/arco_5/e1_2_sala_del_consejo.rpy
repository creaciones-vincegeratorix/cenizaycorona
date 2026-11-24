################################################################################
## Escena 1.2 — La sala del consejo

label a5_e1_2:
    $ vn_current_scene = "a5_e1_2"
    $ save_name = _("Arco 5 · La sala del consejo")
    scene bg a5_e1_2 with fade

    "{i}Una mesa larga de obsidiana, agrietada por dentro, con vetas que laten cuando alguien miente. Siete sillas. Siete Señores.{/i}"

    "{i}El mapa del mundo cuelga de la pared, pintado en piel de aventurero muerto: cinco continentes, una mentira en cada frontera. En el centro, el mar que separa el Continente Demoníaco del Continente Central, tachado con tiza roja.{/i}"

    show fg kazuki_en_vorgath at left with dissolve
    show fg zarn at right with dissolve

    "{i}Zarn, un anciano de escamas grises con una balanza de bronce colgada del cuello, toma la palabra.{/i}"

    zarn "No estoy en contra de la guerra. Estoy en contra de la guerra con el estómago vacío. Somos setenta mil bocas en el cráter y las lomas."

    zarn "Producimos cristal, esclavos de carga, maná embotellado, acero de Gaslow. Trigo, no. El trigo es una derrota geológica. Cada cosecha nos cuesta magia de tierra que no tenemos. Los humanos lo cultivan con estiércol y paciencia. Es obsceno."

    hide fg zarn with dissolve

    "{i}Kurama, mujer de la raza del mar con branquias en el cuello y una sonrisa de mercader, se inclina sobre la mesa.{/i}"

    kurama "Los humanos también cultivan el miedo, y ese sí que es un buen negocio. Mi flota puede bloquear Puerto Oeste y Puerto Este en dos lunas."

    kurama "Que no salga grano, que no entre hierro. La hambruna hace por nosotros lo que no hace la espada. Y cobro por el servicio."

    show fg gorza at right with dissolve

    "{i}Gorza, una mole de piedra y cuerno que habla con la boca llena, golpea la obsidiana.{/i}"

    gorza "Que salga la flota. Que entre la hambruna. Y cuando se rindan, que los huesos los quiera Dios. Yo pido la vanguardia. Hace un año que no rompo una línea de piqueros. Me pica la sangre."

    hide fg gorza with dissolve

    "{i}Velk, un demonio menor de Puerto Viento con una cicatriz de sable en la cara, niega despacio.{/i}"

    velk "Los piratas no nos quieren. Los humanos del Continente Central compran nuestro contrabando y rezan por nosotros en voz baja. Si les declaramos la guerra, nos cerrarán los puertos."

    velk "Prefiero venderles grano falso, con piedras, y comprarles sus niños a precio de mercado."

    "{i}Urag, un joven Migurd con los ojos demasiado brillantes, responde sin parpadear.{/i}"

    urag "Los niños son un mal negocio. Comen, crecen y escapan. Los adultos rinden más. Una cuadrilla de carga, bien encadenada, mueve una cantera."

    urag "El Continente Central tiene mil aldeas como la que perdimos en la Zona de Conflicto. Mil aldeadas de trigo y de brazos. No hay que matar a todos. Hay que {i}medirlos{/i}."

    "{i}Hablo con la voz de Vorgath, que es la mía, que es la de él.{/i}"

    kv "Urag tiene la palabra que me gusta. Medir."

    "{i}Silencio. La obsidiana crepita.{/i}"

    show fg zarn at right with dissolve

    kv "Zarn. Tus cuentas. ¿Cuánto trigo necesitamos para otoño?"

    zarn "Para no comernos entre nosotros: cuatro mil toneladas. Para la guerra: el doble. Para la guerra y los esclavos que la trabajan: diez mil."

    kv "¿Y cuánto podemos sacar del Continente Central sin guerra?"

    zarn "Nada. Ellos no nos venden. Nos temen y nos necesitan a la vez, y el miedo gana."

    kv "Entonces la guerra no es una opción. Es una cosecha."

    kn "Cosecha. Cosecha. La palabra me queda bien. En mi vida anterior los trámites se pagaban con sellos; aquí se pagan con cosechas."

    hide fg zarn with dissolve

    "{i}Tessak, un Superd gigante que habla despacio con la voz de una cueva, interviene desde el fondo.{/i}"

    tessak "Y la Iglesia. Y el héroe que convocarán. Milis tiene la Carretera de la Espada Santa. Asura tiene oro. Si los tocamos, vendrá el héroe. El de la magia del tiempo. El que mató al primer Señor Demonio."

    kv "El héroe no ha nacido. O no ha sido convocado. O no ha llegado. Los dioses tienen depósitos de héroes y a veces se les pudre la mercancía."

    show fg sera_demonio at right with dissolve

    "{i}Sera se acerca y habla en voz baja, solo para mí.{/i}"

    sera "El de la Zona de Conflicto me contó que ya hay sacerdotes reuniendo doncellas. Que buscan al elegido. Que el rey de Asura paga el viaje de los sabios."

    kv "¿Y qué hacen los sabios?"

    sera "Esperar. Como todos."

    "{i}Una risa seca escapa de mi garganta. Nadie más se ríe.{/i}"

    menu:
        "La primera presa. ¿Dónde golpear primero?"

        "La Zona de Conflicto — mercenarios, nadie que los vengue":
            "{i}Rápido, barato, sangre fresca. Reinos que nacen y mueren sin dejar nombre en ningún tratado.{/i}"
            hide fg sera_demonio with dissolve
            hide fg kazuki_en_vorgath with dissolve
            return "a5_e2_1"

        "Una aldea fronteriza de Valdoria — trigo y riesgo":
            "{i}Cerca de la Zona, pero bajo la bandera de Asura. Trigo abundante, y la Coalición tendrá un nombre que odiar.{/i}"
            hide fg sera_demonio with dissolve
            hide fg kazuki_en_vorgath with dissolve
            return "a5_e2_2"

        "Esperar una luna y bloquear los puertos primero":
            "{i}Kurama estrangula los puertos; el hambre trabaja. Más lento, más caro, menos miedo.{/i}"
            kv "Kurama. Tus naves. Zarn, el grano del bloqueo. Urag, las cuadrillas de carga. Gorza, guarda los puños. Y Sera."
            sera "¿Señor?"
            kv "Duerme. Mañana empezamos a morir de otra manera."
            hide fg sera_demonio with dissolve
            hide fg kazuki_en_vorgath with dissolve
            return "a5_e1_3"
