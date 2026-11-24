################################################################################
## Escena 3.1 — El corredor de la muerte, 7:00 a. m.

label a0_e3_1:
    $ vn_current_scene = "a0_e3_1"
    $ save_name = _("Arco 0 · El corredor de la muerte")
    scene bg a0_e3_1 with fade

    "{i}El corredor de la muerte. 7:00 a. m.{/i}"

    "{i}El pabellón de la muerte es un pasillo largo, limpio, con una luz blanca que no hace sombras. Las celdas se abren de una en una, como una caja de música triste.{/i}"

    "{i}Huele a lejía, a cera, a ropa recién lavada, y a algo más, a algo dulzón y metálico que se cuela por el aire acondicionado y que no se puede quitar: el olor de la gente que espera aquí, el olor de la espera, el olor del último día.{/i}"

    ishida "Levántate. Vístete."

    "{i}Me da una bolsa de tela. Dentro: ropa blanca. Pantalón blanco, camisa blanca, calcetines blancos, zapatillas blancas. Un traje de no ser nadie. Un uniforme de ausencia.{/i}"

    "{i}Me visto. El espejo del lavabo me devuelve una cara que no conozco, blanca, en blanco, una cara de papel, una cara de trámite, y me quito el reloj, y lo dejo en la bolsa, y el tiempo se queda fuera, ya no me pertenece, y eso me alivia.{/i}"

    show fg kazuki_moderno at center with dissolve

    k "¿Qué hora es?"

    ishida "Las siete."

    k "Gracias."

    "{i}Ishida se queda mirándome, con la mano en la puerta.{/i}"

    ishida "¿Quieres desayunar?"

    k "No."

    ishida "Te han dejado arroz. Pescado. Sopa. Una ciruela. Es la costumbre."

    k "La última comida es una costumbre. Las costumbres son trámites que se hacen sin pensar. No quiero una costumbre. Quiero un trámite."

    "{i}Asiente, con la cara larga.{/i}"

    ishida "Bueno. Bueno. Ya lo llevo yo."

    "{i}Se lleva la bandeja. Al llegar a la puerta, se detiene.{/i}"

    ishida "Oye. Yo también tengo... yo también."

    "{i}Se arrepiente de cada palabra.{/i}"

    ishida "Perdona. Olvida que he hablado."

    k "No me ha dado tiempo a oír nada."

    hide fg kazuki_moderno with dissolve

    "{i}Se va. La puerta se cierra. El pasillo está en silencio. A lo lejos, se oye una radio, muy bajita, una canción de los ochenta, una canción de amor, de esas que hablan de playas y de veranos.{/i}"

    "{i}La canción no debería estar aquí, no tiene sentido, y sin embargo sigue sonando, tonta, amable, una canción de gente que va a vivir.{/i}"

    "{i}Y yo voy a caminar hacia una sala que está al final del pasillo, una sala blanca, una sala con una plataforma y una soga.{/i}"

    "{i}Y la canción se va a quedar atrás, y yo me voy a quedar atrás, y la canción me va a sobrevivir, y eso es bueno: que algo sobreviva, que algo se quede cantando.{/i}"

    return
