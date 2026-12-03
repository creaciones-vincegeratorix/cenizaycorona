label a3_e5_4c:

    $ vn_current_scene = "a3_e5_4c"
    $ save_name = _("Arco 3 · El precio del Ojo")

    scene bg a3_e5_4c with fade

    "Vuelvo solo al Ojo Viejo. Sera se queda en la carretera. No quiere deberle nada a un Ojo."

    ojo_viejo "¿Sabes lo que cobro? No cobro oro. Cobro una mentira."

    ke "¿Una mentira?"

    ojo_viejo "Una mentira que te hayas creído. Dame una. Y te digo el camino."

    ke "{i}(pensando){/i} Creí que no era un monstruo. Que era una víctima. Que el cuerpo de Eberardo me había elegido por algo. Que había un motivo."

    ojo_viejo "{i}(sonriendo, con los ojos de remolino){/i} Buena mentira. La mayoría se cree que son héroes. Tú te crees que eres una víctima, que es la mentira más cómoda de todas."

    ojo_viejo "El camino es por Gaslow, al este. Tres días. Y te diré otra cosa, gratis: la chica del puente no te va a salvar siempre."

    ojo_viejo "La chica del puente se va a cansar. Las que miran sin asco se cansan de que no haya nadie que las mire igual."

    "Me voy. Las palabras del Ojo Viejo se me quedan en el cuerpo como una astilla."

    show fg sera at center with dissolve

    "Sera me espera en la carretera, con la espada al hombro, con la cara sucia, con los ojos cansados. La miro. Me mira. No nos decimos nada. Caminamos."

    hide fg sera with dissolve

    return "a3_e6_1"
