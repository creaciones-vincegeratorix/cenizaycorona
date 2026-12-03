label a3_e5_3:

    $ vn_current_scene = "a3_e5_3"
    $ save_name = _("Arco 3 · Los Ojos Demoníacos")

    scene bg a3_e5_3 with fade

    "En Gaslow hay un pozo de maná que respira, y al lado del pozo, un demonio viejo. Es de la estirpe de los que tienen los ojos demoníacos: las pupilas son verticales, de felino, y el iris es un remolino de colores que no tienen nombre."

    "Está sentado en una piedra, con un chaleco de cuero y una pipa de concha. No es hostil. Es curioso."

    show fg sera at right with dissolve

    ojo_viejo "Pasa, pasa. No muerdo. Morder es de perros, y yo soy un gato."

    sera "{i}(con la espada medio desenvainada){/i} ¿Qué eres?"

    ojo_viejo "Soy un Ojo. De los que quedan. Los jóvenes tienen los ojos de la raza, pero no el oficio. Yo tengo el oficio. Miro y ya está."

    ke "¿Y qué ves?"

    ojo_viejo "{i}(clavándome la mirada){/i} Te veo a ti. Te veo a los dos. Te veo el cuerpo. Te veo el alma. Te veo la costura."

    ke "{i}(frío){/i} No hay costura."

    ojo_viejo "{i}(riendo){/i} Claro que no. Claro que no. El agua tampoco tiene costuras, ¿verdad? Pero se moja."

    "Se me acerca. Su pipa huele a hierbas que no son hierbas. Me toca la frente con un dedo frío."

    ojo_viejo "Ese cuerpo no es tu casa. Tú eres el inquilino que se está comiendo la pared. Comes despacio, eso sí. Despacito. Como los buenos inquilinos."

    ojo_viejo "Te estás comiendo la pared y la pared no se queja, porque las paredes no tienen boca. Pero yo sí."

    ojo_viejo "Y te digo: cuando te comas la última viga, no va a quedar casa. Y entonces vas a tener que construir otra con lo que tengas a mano. Y lo que tengas a mano va a ser demonio."

    sera "{i}(cortante){/i} Basta."

    ojo_viejo "{i}(retrocediendo, sonriendo){/i} No me enfado. Soy un gato. Los gatos vemos y callamos. Y si no callamos, es porque el ratón es interesante."

    "Se queda en su piedra, fumando. Nos vamos. Sera no habla hasta que el pozo queda atrás."

    sera "No le hagas caso. Los Ojos ven maná, no verdades."

    ke "¿Y si lo que vio era verdad?"

    sera "{i}(sin responder){/i} Camina."

    menu:
        "¿Qué ruta tomáis hacia Rikarisu?"

        "Por Kurasuma, el camino largo y seguro":
            $ a3_ruta_gaslow = "kurasuma"
            return "a3_e5_4a"

        "Por el Bosque Petrificado, el atajo":
            $ a3_ruta_gaslow = "bosque"
            return "a3_e5_4b"

        "Preguntar al Ojo Viejo el camino":
            $ a3_ruta_gaslow = "ojo"
            return "a3_e5_4c"
