label a4_e5_2:
    $ vn_current_scene = "a4_e5_2"
    $ save_name = _("Arco 4 · El golpe que no basta")
    scene bg a4_e5_2 with fade

    "{i}Vorgath no se cae. Vorgath se lleva la mano a la espalda, se mira los dedos, se mira la sangre, y se ríe.{/i}"

    show fg vorgath at right with dissolve
    show fg eberardo_poseido at left with dissolve

    "{i}Ríe con sangre en los dientes.{/i}"

    vorgath "¡Mi confesor! ¡Y la de la jarra! ¡Dos trámites mal hechos!"

    "{i}Vorgath se levanta. El trono de hueso se astilla. La espada sigue clavada y Sera sigue aferrada al pomo y Vorgath la sacude como se sacude un perro del agua.{/i}"

    kn "Anoto: no basta. Anoto: nunca basta. Anoto: hay que hacerlo dos veces, siempre hay que hacerlo dos veces, como los trámites, como la firma y el sello, como la copia y el original."

    "{i}Kazuki salta a la espalda de Vorgath. Es una escena ridícula: un demonio de un metro y medio montado en otro de tres, con las manos en la garganta, con los cuernos clavados en la nuca.{/i}"

    "{i}Sera, en el suelo, con la boca llena de sangre ajena, se levanta con el cuchillo de caza que Kazuki trajo desde Liria —el mismo, el de la cocina, el que limpiaba Elena— y lo hunde por el oído derecho.{/i}"

    "{i}Vorgath cae, despacio, como una torre.{/i}"

    vorgath "Ah. Ah. Ah."

    hide fg vorgath with dissolve

    "{i}El cráter se sacude una vez. Una sola vez. Luego, silencio.{/i}"

    show fg sera at right with dissolve

    "{i}Sera, en el suelo, mirando arriba, jadea.{/i}"

    sera "Está."

    ke "Está."

    "{i}Y los dos se ríen. Se ríen de una risa corta y enferma, la risa de los que han roto algo que no se puede pegar y que ya no piensan en pegarlo.{/i}"

    menu:
        "{i}La puñalada.{/i}"

        "Apurar a Vorgath.":
            "{i}Te arrodillas junto a la garganta rota y le quitas el aliento con la mano. El cuerpo gigante se resiste como una cerradura oxidada; tardas más de lo que creías.{/i}"
            hide fg sera with dissolve
            hide fg eberardo_poseido with dissolve
            scene black with fade
            return "a4_e6_1"

        "Dejarlo morir solo.":
            "{i}Le das la espalda y te sientas contra las astillas del trono. El resuello detrás de ti tarda todavía más en apagarse, hilo a hilo, bajo la boca abierta del cráter.{/i}"
            hide fg sera with dissolve
            hide fg eberardo_poseido with dissolve
            scene black with fade
            return "a4_e6_1"

        "Sentarte a escuchar.":
            "{i}Te sientas en el suelo junto a su cabeza enorme y le escuchas la última historia: algo sobre un pastor, un puente y una deuda vieja. Vorgath muere contándola.{/i}"
            if vn_conto_cinco_vorgath:
                vorgath "Cinco... padre. Un número limpio..."
                "{i}Muere sabiendo quién eras. Sera escucha el susurro desde las sombras, pero no pregunta nada todavía.{/i}"
            hide fg sera with dissolve
            hide fg eberardo_poseido with dissolve
            scene black with fade
            return "a4_e6_1"
