################################################################################
## Escena 1.1 — Rikarisu, la garganta del trono, hora de las cenizas

label a5_e1_1:
    $ vn_current_scene = "a5_e1_1"
    $ save_name = _("Arco 5 · La garganta del trono")
    scene bg a5_e1_1 with fade

    "{i}El sonido de agua subterránea es constante, como una cuenta que nadie termina de pagar. Antorchas de fuego verde arden en cuencos de basalto.{/i}"

    "{i}El trono es una losa negra con vetas rojas, tallada para un cuerpo que no es el mío. Las cámaras del cráter son frías; el maná espesa el aire y lo vuelve dulzón, como fruta pasada. Eco. Siempre eco.{/i}"

    show fg kazuki_en_vorgath at center with dissolve

    kv "El cráter huele a moneda vieja."

    kn "Pienso eso antes de pensar nada piadoso, y la primera voz que me sale no es la mía. Es la de él: una cadencia lenta, educada, de anfitrión."

    kn "El cuerpo recuerda la cortesía aunque el alma haya cambiado de inquilino. A veces, cuando me siento en la losa, la columna se endereza sola y las manos, estas manos de dos metros y medio con garras negras, se cruzan sobre las rodillas con una delicadeza horrible."

    kn "Otras veces la boca sonríe antes de que yo decida sonreír. Lo llamo el inquilino. No responde. Solo deja muecas."

    kn "Me miro las palmas. Escamas frías. Venas que brillan cuando el maná sube."

    kn "Cuarenta años de oficinista en Tokio, veintisiete de ellos contando papeles, y ahora cuento otra cosa: granos, carros, bocas, cadenas, corazones. Un trámite es un trámite. Cambia el membrete y poco más."

    kn "El alma de Eberardo no está aquí. Lo digo porque a veces busco su voz, el sacerdote que fue mi primera casa, la costumbre de bendecir el pan y la frente. No está. Se quedó en un cuerpo que abandoné cuando dejó de servir."

    kn "Lo que queda es la costumbre de la costumbre: a veces, con una copa en la mano, el pulgar traza una cruz en el aire. No la hago. La dejo que pase. El inquilino de Vorgath hace lo mismo con una copa de vino, con una garganta que se inclina dos dedos."

    show fg kazuki_en_vorgath at left with dissolve
    show fg sera_demonio at right with dissolve

    "{i}Sera aparece en la puerta, con la espada al hombro y el pelo recogido en un moño sucio.{/i}"

    sera "¿Señor? Están todos en la sala. Zarn ha traído sus cuentas. Kurama ha traído sus deudas."

    sera "Gorza ha traído un dedo de un explorador que se perdió. Lo ha traído en una caja de salmuera, como un jamón. No sé si es broma."

    kv "¿Es broma?"

    sera "Con Gorza nunca se sabe. Por eso le va bien."

    kv "Que pasen. Y Sera."

    sera "¿Señor?"

    kv "Si Zarn me habla de prudencia, tú me miras. Si me mira, yo recuerdo por qué estoy aquí."

    "{i}Una sonrisa rota cruza su rostro, de demonio y de otra cosa más vieja.{/i}"

    sera "Estoy aquí porque usted es el primero que no me compadece. No voy a fallar."

    hide fg sera_demonio with dissolve

    "{i}Cruza el umbral. El fuego verde tiñe sus ojos; ya no son ojos humanos del todo, pero la forma de evitar la mirada sigue siendo la de la chica del puente. El monstruo conserva los músculos del miedo.{/i}"

    hide fg kazuki_en_vorgath with dissolve
    return "a5_e1_2"
