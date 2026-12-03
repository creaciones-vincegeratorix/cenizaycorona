################################################################################
## Escena 1.2 — La oficina de trámites, pasillo B, 9:03 a. m.

label a0_e1_2:
    $ vn_current_scene = "a0_e1_2"
    $ save_name = _("Arco 0 · La oficina de trámites")
    scene bg a0_e1_2 with fade

    "{i}La oficina de trámites, pasillo B. 9:03 a. m.{/i}"

    "{i}Un pasillo largo, gris, con una fila de sillas de plástico y un mostrador con un cristal de metacrilato. La luz es la misma de todas las oficinas del mundo: una luz que borra las caras.{/i}"

    "{i}Hay un reloj redondo, manecillas negras, que avanza con un tic-tac que se oye demasiado. En el mostrador, una funcionaria con gafas de montura gruesa. Tiene un sello de goma, un tampón y una pila de impresos.{/i}"

    show fg kazuki_moderno at center with dissolve

    "Funcionaria" "¿Documento?"

    "{i}Kazuki le entrega el papel.{/i}"

    k "Aquí está."

    "{i}Ella lo mira. Es el impreso de la última voluntad. Lo sella. El tampón hace un ruido seco, definitivo, un ruido que suena a cerrado, a terminado, a no hay vuelta atrás.{/i}"

    "{i}En la esquina del impreso queda una mancha de tinta azul, irregular, como un mapa, como un país pequeño, como una isla.{/i}"

    "Funcionaria" "Firme aquí. Y aquí. Y aquí."

    "{i}Kazuki firma.{/i}"

    k "Gracias.{#formal}"

    "{i}Ella pregunta sin levantar la vista.{/i}"

    "Funcionaria" "¿Necesita una copia del certificado de defunción?"

    "{i}Pausa. La palabra queda en el aire, gorda, tonta, absurda, porque un certificado de defunción es el trámite que uno no puede recoger, es la guía de sí mismo, es el papel que dice que uno ha dejado de ser.{/i}"

    "{i}Y sin embargo ella lo pregunta como si fuera lo normal, como si fuera un trámite más, y lo es, lo es, todo es un trámite más.{/i}"

    "{i}Muy bajo.{/i}"

    k "No. No. Eso... eso lo recoge mi hermano. Mi hermano lo recoge."

    "{i}Por primera vez lo mira. Y lo ve. Y se arrepiente de haberlo visto.{/i}"

    "Funcionaria" "Lo siento."

    k "No se disculpe. Usted no ha hecho nada. Nadie ha hecho nada."

    k "Eso es lo que no entiende la gente, que nadie ha hecho nada, que todos hemos hecho lo que nos tocaba, que el tren ha salido a su hora, que el café estaba caliente, que el impreso estaba en regla, y sin embargo..."

    "{i}Se calla. El tic-tac del reloj. La vista se detiene en la mancha azul del sello, que se va secando, que se va apagando, que se queda oscura, que se queda como una mancha de tinta sobre un mapa que ya no existe.{/i}"

    k "¿Usted cree que un trámite puede pagar algo? ¿Que si rellenas las casillas correctas, si sellas en el sitio correcto, si firmas en el orden correcto, eso cambia algo?"

    k "Porque yo he rellenado casillas toda mi vida, he sellado, he firmado, he archivado, he guardado copias, he hecho los trámites todos, y aquí estoy."

    k "Y el trámite me ha traído hasta aquí, y no me ha sacado de aquí, y no me va a sacar de aquí, y sin embargo sigo haciéndolos, porque es lo único que me queda, la única cosa que sé hacer."

    k "La única cosa que me hace sentir que el mundo sigue girando, que el mundo no se ha detenido, que el mundo es un sitio donde todavía se puede sellar un papel."

    "{i}La funcionaria no responde. Tiene los ojos húmedos, y eso es peor que el asco, porque el asco al menos es limpio, el asco es honesto, pero las lágrimas de una desconocida son una deuda que uno no puede pagar.{/i}"

    "Funcionaria" "¿Quiere un vaso de agua?"

    k "No. Quiero que me diga la hora."

    "Funcionaria" "Las nueve y cinco."

    k "Gracias.{#formal}"

    "{i}Se levanta.{/i}"

    k "Mañana a esta hora ya no le voy a poder dar las gracias. Eso es lo que me duele, ¿sabe? No lo de mañana. Lo de no poder dar las gracias. Un trámite sin gracias no es un trámite."

    hide fg kazuki_moderno with dissolve

    "{i}Sale. El pasillo se lo traga. Queda sola la puerta de salida, por donde entra un chorro de luz blanca, de sol de invierno, de un sol que no calienta, que es solo luz, que es solo una lámpara más.{/i}"

    return
