## Arco 2 · Escena 5.1 — El cuerpo cambia

label a2_e5_1:
    $ vn_current_scene = "a2_e5_1"
    $ save_name = _("Arco 2 · El cuerpo cambia")
    scene black with fade
    centered "{size=34}{b}Capítulo 5 — El precio{/b}{/size}"
    scene bg a2_e5_1 with fade

    "{i}Una habitación de huéspedes. El espejo de latón. La luz de la mañana, verde. Un vaso de agua que tiembla en la mano.{/i}"
    show fg eberardo_poseido at center with dissolve
    kn "El cuerpo cambia. Lo noto al despertar, antes de abrir los ojos: un peso nuevo en el pecho, una sed que no es de agua, una frialdad en los dedos que no es de frío. Abro los ojos."
    kn "Las ojeras de Eberardo, que ya eran profundas, ahora son dos pozos, dos pozos con un fondo que no se ve. La piel, que era de un hombre de pueblo, ahora es de un hombre de cripta. La boca sabe a cobre."
    kn "Y el maná: el maná es un hilo que antes era una grieta y ahora es una herida, y la herida pide. Pide. Pide más luz, más sangre, más corazón, más. El cuerpo de un sanador es un depósito; el cuerpo de un devorador es un pozo sin fondo."
    kn "Y yo estoy convirtiendo un depósito en un pozo, gota a gota, monstruo a monstruo, cura a cura."
    kn "En el espejo, la cara. La cara de Eberardo se me queda grande. Los pómulos asoman. Los ojos se hunden. La barba crece más rápida, o eso me parece, o eso quiero. El cuerpo se está gastando."
    kn "El cuerpo se está gastando y yo lo estoy gastando, y lo peor es que el cuerpo no se queja. El cuerpo reza."
    kn "El cuerpo reza por Mara y por Luz y por la casa y por mí, que soy el monstruo que lo habita, y el cuerpo reza y no entiende que la oración no llena el pozo."
    "{i}(una voz, más débil, como desde el fondo de un pozo){/i}"
    eb_int "...descansa... confiesa... perdona..."
    kn "No. No hay descanso. No hay confesión. No hay perdón. Hay sur. Hay mar. Hay un cuerpo que aguanta dos semanas más si lo alimento, y hay que alimentarlo. Apunta: el cuerpo es una prenda que no es tuya, y las prendas se rompen."
    kn "Las prendas se rompen y las pagan. ¿Quién paga? ¿Quién pone el dinero?"

    return "a2_e5_2"
