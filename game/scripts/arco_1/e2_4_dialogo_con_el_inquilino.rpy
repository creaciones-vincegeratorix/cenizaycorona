## Arco 1 — Capítulo 2, Escena 2.4: Diálogo con el inquilino

label a1_e2_4:
    $ vn_current_scene = "a1_e2_4"
    $ save_name = _("Arco 1 · Diálogo con el inquilino")
    scene bg a1_e2_4 with fade

    show fg eberardo at center with dissolve

    "{i}El cuerpo se queda quieto. La boca no se mueve. La voz de Eberardo sube, no desde fuera, sino desde dentro, como un eco que vuelve de un pozo.{/i}"

    eb_int "¿Quién eres?"

    kn "Le contesto con la mente, que es lo único que tengo. Le digo: Kazuki Tōdō. Le digo: me ejecutaron. Le digo: no sé cómo he llegado. Le digo: tú estabas muriendo y yo me he colado."

    kn "La voz de Eberardo tarda en responder. Cuando responde, no dice lo que espero."

    eb_int "Sé lo que eres. Olías a cáñamo y a muerte. Olías a los pasillos."

    kn "La voz se apaga. El cuerpo se queda frío. Me quedo con la pregunta que no he hecho: si Eberardo sabe lo que soy, ¿por qué no me ha echado? ¿Por qué no ha gritado?"

    kn "¿Por qué dice «devuélveme» en vez de «lárgate»? ¿Por qué tiene miedo? ¿Por qué, en el fondo, suena casi aliviado?"

    hide fg eberardo with dissolve

    "{i}No hay respuesta. El cuerpo se duerme. La lámpara, apagada, echa humo negro.{/i}"

    return "a1_e2_5"
