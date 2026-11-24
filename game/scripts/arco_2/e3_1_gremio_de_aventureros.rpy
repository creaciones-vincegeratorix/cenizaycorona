## Arco 2 · Escena 3.1 — El gremio de aventureros

label a2_e3_1:
    $ vn_current_scene = "a2_e3_1"
    $ save_name = _("Arco 2 · El gremio de aventureros")
    scene black with fade
    centered "{size=34}{b}Capítulo 3 — El gremio{/b}{/size}"
    scene bg a2_e3_1 with fade

    "{i}Un antiguo almacén convertido en sede. El olor a cerveza vieja, a cuero, a sudor seco. Un mostrador, un tablón, una escalera que cruje. Un cartel: RANGOS.{/i}"
    show fg eberardo_poseido at left with dissolve
    kn "El gremio de Ashwick es un almacén con mala fama. Por fuera, un letrero con un grifo de tres patas, roto."
    kn "Por dentro, un mostrador de roble, un tablón de anuncios del tamaño de una puerta, y un carro de cerveza que sirve de mesa de reuniones."
    kn "Los aventureros entran y salen con el ruido de los que no tienen nada que perder, que es el ruido más caro del mundo. Aquí el rango lo es todo. El rango es la ropa, la mesa, la cerveza, la cama, la muerte."
    kn "El tablón de rangos dice, de abajo arriba: {b}F, E, D, C, B, A, S, SS.{/b} F es el que entra hoy y sale mañana con una pata rota. E es el que sobrevive una temporada. D es el que ya ha matado algo que no es humano y le ha encontrado el gusto."
    kn "C es el que manda un equipo. B es el que puede cargarse un pueblo pequeño. A es el que los reinos intentan comprar. S es el que los reinos intentan matar."
    kn "Y SS, el último, el que está escrito en letras doradas y nadie ha visto: ese es el que aparece en las canciones mentirosas, el que los niños se inventan para asustarse, el que la Iglesia pone en los sermones como ejemplo de lo que no hay que ser."
    kn "Hay cuarenta F en Ashwick. Hay tres A. No hay ningún SS. El vacío entre A y SS es el sitio donde debería estar Dios, y no está."
    kn "La maestra del gremio es una mujer de cuarenta y pocos, con un ojo de cristal y una cicatriz que le cruza la barbilla. Se llama Dagna. Tiene rango A. Dagna no sonríe, anota. Todo lo anota."
    kn "Anota las entradas, las muertes, las deudas, los escándalos. Dagna es el expediente de Ashwick, y los expedientes no sonríen."
    dagna "¿Nombre?"
    ke "Tomás."
    "{i}(sin levantar la vista){/i}"
    dagna "¿Oficio?"
    ke "Sanador."
    dagna "¿De la Iglesia?"
    ke "Del camino."
    "{i}(levanta el ojo de cristal, lo mira){/i}"
    dagna "El camino no da títulos. Aquí los sanadores entran en F hasta que demuestren que no matan a más de la mitad de los que tocan. ¿Te mato a ti primero si te equivocas?"
    ke "No haría falta. Ya me han matado."
    kn "Dagna anota. Dagna siempre anota. Me da una ficha de cobre con una F grabada. La ficha pesa menos que una moneda y más que una vida. Estoy registrado. Estoy dentro. Estoy en un expediente."

    return "a2_e3_2"
