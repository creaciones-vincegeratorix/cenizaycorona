## Arco 2 · Escena 1.5 — La ermita

label a2_e1_5:
    $ vn_current_scene = "a2_e1_5"
    $ save_name = _("Arco 2 · La ermita")
    scene bg a2_e1_5 with fade

    "{i}Una capilla de piedra sin tejado, un santo de madera sin brazos. Duran, de rodillas. Un guardia joven con una flecha en el muslo.{/i}"
    show fg eberardo at left with dissolve
    show fg duran as fg_duran at right with dissolve
    kn "Duran llega a la ermita antes que yo. Claro. Es honrado: reza."
    kn "Está de rodillas delante del santo sin brazos, con el yelmo en el suelo y la lanza apoyada, y reza por su alma y por las almas de la casa de Eberardo, y el cuerpo de Eberardo, que va por dentro, se me ablanda."
    kn "Se me ablanda y se me humedece y se me queda quieto, y yo tengo que sacudirlo por dentro como quien sacude a un borracho. {i}No ahora. No ahora. Luego. Luego lloramos.{/i}"
    kn "El joven tiene una flecha en el muslo. No es de mí. Es de una rama, de un tropezón, de la torpeza de una armadura que no es de su talla. El caso es que sangra, y la sangre es un lenguaje que Duran entiende mejor que las palabras."
    kn "Se acerca a mí con las manos abiertas, sin la lanza, porque yo soy el sacerdote de la aldea, el que curó a la hija del herrero, el que enterró al perro del alcalde, y los honrados perdonan casi todo a los que curan."
    duran "Padre. Padre, han dicho que... que la casa. Que Mara. Que la niña."
    "{i}(la voz del cuerpo sale sola, áspera, rota){/i}"
    ke "Sí."
    duran "¿Quién?"
    kn "Yo podría decirle: un demonio. Podría decirle: yo. Podría decirle la verdad, que es una frase muy corta y muy larga a la vez: {i}soy yo, estoy dentro, no puedo salir{/i}."
    kn "Pero el cuerpo tiene un reflejo más viejo que la verdad, y el reflejo es el que habla."
    "{i}(señalando al cielo, con la mano que firma){/i}"
    ke "Un demonio. De los del este. Se metió en la casa. Yo no pude."
    kn "Duran baja la cabeza. El viejo y el cuarto bajan la cabeza. El joven, el del muslo, no. El joven me mira con esos ojos de veinte años que todavía creen que el mundo se puede arreglar con una espada. Ese es el peligroso."
    kn "Ese es el que apunto en la lista."
    duran "El muchacho, padre. Échele un rezo. Se desangra."
    kn "Y aquí el cuerpo se me sale de las manos. No puedo evitarlo."
    kn "La mano derecha se abre, los dos dedos bajan, la palma traza la cruz sobre el muslo del joven, y la luz sale, la luz cálida, la luz de la Iglesia, la luz que huele a incienso y a pan, y la herida se cierra, la carne se junta, la sangre vuelve a su sitio, y el joven grita y llora y da las gracias a la Virgen y a mí."
    kn "El cuerpo cura. El cuerpo cura sin que yo se lo pida, con una ternura que no es mía, y yo me quedo por dentro con el corazón acelerado y una cosa que no sé nombrar, una cosa que se parece al odio y se parece al hambre."
    show fg eberardo_poseido at left with dissolve
    kn "Apunta. El reflejo tarda cuatro segundos. La luz dura lo que dura una vela. El cuerpo se queda vacío después, como un cubo. Cuatro segundos. Un empujón. Una caída. Un cuchillo en la garganta de Duran, que reza de rodillas. Podría. Podría."
    kn "Podría."
    show fg eberardo at left with dissolve
    kn "No lo hago."
    kn "Porque el joven me está mirando con gratitud y Duran se ha levantado y me abraza, me abraza con la armadura fría y el olor a sudor, y dice {i}gracias, padre, gracias{/i}, y el cuerpo de Eberardo se rinde del todo y se queda llorando contra el hombro de un hombre honrado, y yo, yo por dentro, hago cuentas."
    kn "Cuatro hombres. Uno herido y contento. Un caballo. Una ermita. Una hora de ventaja."
    hide fg_duran with dissolve
    show fg eberardo_poseido at center with dissolve
    kn "Me separo. Digo que el demonio puede volver, que vayan a la aldea, que cierren las puertas. Duran asiente. El cuerpo quiere quedarse."
    kn "Yo le doy un golpe por dentro, el golpe que se le da a un caballo perezoso, y subo a la mula que han desatado para mí, y me voy por el sendero del hayedo, hacia el este, hacia Ashwick, sin mirar atrás. Que es lo que hacen los monstruos."

    return "a2_e1_6"
