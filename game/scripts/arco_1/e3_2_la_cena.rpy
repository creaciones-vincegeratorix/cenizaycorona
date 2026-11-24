## Arco 1 — Capítulo 3, Escena 3.2: La cena

label a1_e3_2:
    $ vn_current_scene = "a1_e3_2"
    $ save_name = _("Arco 1 · La cena")
    scene bg a1_e3_2 with fade

    "{i}La mesa. Pan, cocido, una jarra de vino aguado. Mara sirve. El cuerpo se sienta en la cabecera, el sitio de Eberardo. Luz a un lado, Elena al otro, Mara enfrente.{/i}"

    "{i}Antes de comer, el cuerpo reza; yo dejo que la boca rece, para que el trámite sea completo. La voz de Eberardo reza bien, por dentro, como un eco. Luz junta las manos. Elena junta las manos pero mira por debajo de los párpados.{/i}"

    show fg mara at left with dissolve
    show fg elena at right with dissolve

    mara "Ha llegado un recado del capitán Duran. Dice que ha habido movimiento en la Zona de Conflicto, que hay que tener los ojos abiertos. Que pasará por aquí mañana."

    ke "Bien. Duran es un buen hombre."

    mara "...Sí."

    "{i}Mara prueba el cocido.{/i}"

    mara "Está bueno, Eberardo. Ha quedado bueno."

    elena "Papá canta en la mesa."

    ke "Hoy no. Hoy estoy cansado."

    elena "Papá siempre canta."

    mara "Elena. Deja a tu padre."

    "{i}Silencio. El tenedor contra el plato. Luz, que no entiende la tensión pero la huele, se aprieta contra el cuerpo.{/i}"

    show fg luz_simbolo at center with dissolve

    luz "Papá, ¿me cuentas el cuento del dragón?"

    ke "...Hoy no, Luz. Hoy estoy cansado."

    luz "Papá nunca dice cansado. Papá dice «estoy contento»."

    "{i}Luz baja la cabeza. La corona de papel sigue en la mesa, junto a su plato, como una cosa que se ha quedado sin dueño. Mara mira la corona y mira al cuerpo, y algo le pasa por la cara, algo que se va tan rápido que no le pongo nombre.{/i}"

    kn "Anoto: la niña dice la verdad. Anoto: los niños dicen la verdad y los adultos las tapan. Anoto: Mara ha notado. Mara siempre nota."

    kn "Mara ha notado que el hombre de su casa ha vuelto con otra voz, y ha decidido no saberlo, porque saberlo es otra cosa, y Mara está cansada de saber cosas."

    kn "Anoto: el traje me sirve mientras nadie mire la etiqueta. Anoto: Luz tiene ocho años. Anoto: el viejo expediente está abierto."

    hide fg luz_simbolo with dissolve
    hide fg elena with dissolve
    hide fg mara with dissolve

    "{i}Después de comer, el cuerpo ayuda a recoger. Mara baña a Luz. Elena tiende la ropa en el patio, a oscuras, y mira a la luna, que está llena.{/i}"

    "{i}El cuerpo sube al dormitorio con Mara. La cama es una cama de matrimonio, con dos almohadas, con las sábanas de lino. Mara se desnuda de espaldas, sin prisa, con la costumbre.{/i}"

    "{i}Yo miro al techo. Mara se duerme. Yo no. Yo hago inventario de la casa: la higuera, la escalera, la puerta de los niños, la cerradura que no cierra, el cuchillo de Elena.{/i}"

    return
