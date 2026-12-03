## Arco 1 — Capítulo 1, Escena 1.5: El reflejo

label a1_e1_5:
    $ vn_current_scene = "a1_e1_5"
    $ save_name = _("Arco 1 · El reflejo")
    scene bg a1_e1_5 with fade

    show fg eberardo at center with dissolve

    "{i}Cierro la mandíbula. Me siento en la piedra de la fuente. Me niego. El cuerpo se levanta igual, camina igual, se arrodilla igual.{/i}"

    "{i}Me quedo dentro, en un rincón, con las manos atadas, y veo cómo las manos del cuerpo se posan sobre la herida del tratante. La luz sale. La herida se cierra. El tratante se va. Cuando el cuerpo vuelve a la fuente, yo no he hecho nada y todo está hecho.{/i}"

    kn "Lección: negarse es una forma de consentimiento. Lección: el cuerpo tiene una mano libre y firma con mi nombre. Lección: si el cuerpo decide rezar, reza; si decide curar, cura; si decide caminar, camina."

    kn "Yo solo decido las notas mentales. Las notas mentales no paran nada. Las notas mentales son lo único que tengo, y son inútiles."

    hide fg eberardo with dissolve

    "{i}El cuerpo sigue la carretera. El sol baja. El valle de Brumalbajo se abre, verde y sucio, con el humo de las chimeneas, con el campanario de Liria en el centro, con la Cordillera del Dragón Rojo cerrando el horizonte como una tapa.{/i}"

    eb_int "Devuélveme."

    "{i}Una palabra. La voz se apaga, como una lámpara a la que le queda aceite para un minuto.{/i}"

    return "a1_e2_1"
