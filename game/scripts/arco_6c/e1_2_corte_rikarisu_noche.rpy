## Arco 6c — Capítulo 1 — Escena 1.2: La corte de Rikarisu, la misma noche

label a6c_e1_2:

    $ vn_current_scene = "a6c_e1_2"
    $ save_name = _("Arco 6c · La corte de Rikarisu")
    scene bg a6c_e1_2 with fade

    "{i}El trono del cráter es una silla de basalto negra, demasiado grande para un hombre y demasiado pequeña para un Señor. A su lado, una mesa de guerra con mapas, recortes de prensa de los reinos, y una pila de papeles que nadie más entiende.{/i}"

    "{i}Las luces son rojas por el reflejo del maná en las paredes. Sera está de pie junto al trono, con la espada del Grifo envainada y la mano sobre el pomo, como si la espada fuera un bastón y ella una anciana.{/i}"

    show fg kazuki_en_vorgath at left with dissolve
    show fg sera_demonio at right with dissolve

    kv "El héroe tiene diecisiete años. Nota: los héroes de diecisiete años mueren igual que los de cuarenta; solo que con menos papeles."

    kv "Nota: la princesa tiene diecinueve y cree que el mundo se arregla con vendas. Nota: el sabio tiene setenta y cree que el mundo se arregla con mapas. Nota: la capitana cree que se arregla con un hacha."

    kv "Nota: el príncipe de Asura no cree en nada y se ha llevado la caballería a guardar un flanco que no existe. Nota: el héroe lo sabe. Nota: va a ir."

    sera "¿Cómo lo sabes?"

    kv "Porque es un trámite. Hace lo correcto aunque mate. Es lo único que sabe hacer."

    sera "¿Y tú qué sabes hacer?"

    kv "Esperar."

    "{i}Pasa una hoja. La hoja es una lista de esclavos: nombres, edades, pesos, precios. La lee con la misma cara con que leería una lista de la compra.{/i}"

    "{i}Marca tres casillas con un lápiz. El lápiz es de los que usan los escribas humanos; lo consiguió en una aldea del sur y le resulta cómodo.{/i}"

    kv "El paso está sembrado. Un Contrato de Ancla: un Pacto de Sangre al revés. No esclaviza al que lo firma. Esclaviza al ejército entero si el que lo rompe no paga."

    kv "El ancla tiene que ser un alma convocada de fuera. Una alma de otro mundo. Nota: el único alma de otro mundo que hay en el continente, además de la mía, es la del héroe. Nota: él lo verá. Nota: pagará."

    sera "¿Y si no paga?"

    kv "Paga. Los de su especie siempre pagan. Es lo único que saben hacer."

    sera "Y si no paga, ¿qué?"

    kv "Entonces el ejército queda atado al cuerpo que yo habito. Cuatro mil hombres con un solo dueño. Es una forma de ganar."

    sera "No me gusta."

    kv "No te tiene que gustar. Te tiene que alimentar."

    "{i}Sera mira el mapa. Sus ojos se detienen en un punto: el valle de Brumalbajo, la aldea de Liria. No dice nada. Kazuki no se lo nota, o hace como que no se lo nota, que es lo mismo.{/i}"

    kv "Mañana avanza la primera línea. No los aniquiles. Déjalos venir. Que lleguen al paso y vean el círculo. Que el héroe los saque. Que el héroe pague. Y después, que se vayan."

    kv "Nota: un ejército sin cabeza no es un ejército. Es una muchedumbre con miedo. La muchedumbre con miedo es más útil que el ejército: pide la paz."

    sera "¿Y si no la pide?"

    kv "La pide. La piden siempre. Es lo siguiente en la lista."

    "{i}Cierra la carpeta. El sonido es seco, como una puerta.{/i}"

    kv "Nota: el héroe muere mañana. Nota: no lo celebre. Nota: un héroe muerto no es una victoria; es un préstamo."

    kv "La esperanza que se pierde pesa más que la esperanza que se tiene. Los humanos la van a pagar en años. Nota: nosotros cobramos en la Paz."

    hide fg kazuki_en_vorgath with dissolve
    hide fg sera_demonio with dissolve

    return
