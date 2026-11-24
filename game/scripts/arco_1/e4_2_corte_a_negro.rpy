## Arco 1 — Capítulo 4, Escena 4.2: La noche del cuarto (corte a negro)

label a1_e4_2:
    $ vn_current_scene = "a1_e4_2"
    $ save_name = _("Arco 1 · La noche del cuarto")
    scene bg a1_e4_2 with fade

    "{i}Noche. La casa dormida. La lámpara de la cocina apagada. La higuera contra la luna. El cuerpo se levanta de la cama de Mara sin hacer ruido; Mara duerme, o finge.{/i}"

    "{i}El cuerpo baja por el pasillo. La puerta de los niños está abierta. Luz duerme de boca arriba, con la corona de papel en el pecho. Elena duerme en la otra cama, con el cuchillo bajo la almohada.{/i}"

    kn "Yo no he decidido nada. El cuerpo ha decidido. El cuerpo se ha levantado solo, con esa precisión de sonámbulo, y yo voy dentro, y lo veo todo, y no puedo parar."

    kn "La puerta está abierta. Luz está dormida. El viejo expediente está abierto. El viejo expediente se ha abierto solo, con la casa dormida, con la madre dormida, con la hermana dormida, con la corona de papel sobre el pecho de la niña."

    show fg luz_simbolo at center with dissolve

    "{i}El cuerpo se sienta en la orilla de la cama de Luz. La manta de lana. La respiración de la niña, que sube y baja. La mano del cuerpo sube. La mano se detiene sobre la mejilla de la niña. La mejilla está caliente.{/i}"

    luz "{i}(dormida, sin abrir los ojos){/i} ¿Papá...?"

    ke "Soy yo."

    luz "...¿Vienes a rezar?"

    kn "La mano del cuerpo se queda sobre la mejilla. La mejilla está caliente. La mano no se mueve. La mano se queda un instante más de lo que se queda una mano de padre."

    kn "El viejo expediente se abre entero, con sus cinco tapas, con sus cinco nombres, con sus cinco cierres."

    kn "El cuerpo quiere. El cuerpo quiere con una fuerza que no es de Eberardo, que es de mí, que es del viejo expediente, que es del pasillo con la silla que chirría, que es del martes por la mañana con la puntualidad de un tren."

    kn "Yo no quiero. Yo quiero. No hay diferencia. La mano está en la mejilla. La mejilla está caliente."

    hide fg luz_simbolo with dissolve
    scene black with fade
    pause 1.5

    return
