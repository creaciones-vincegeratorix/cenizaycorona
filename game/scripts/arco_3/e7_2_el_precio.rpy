label a3_e7_2:

    $ vn_current_scene = "a3_e7_2"
    $ save_name = _("Arco 3 · El precio")

    scene bg a3_e7_2 with fade
    show fg eberardo_poseido at left with dissolve

    "El cuerpo de Eberardo ya no es el de Eberardo. En el espejo de un charco, veo mis ojos: la pupila se ha hecho vertical, como la del Ojo Viejo."

    "El pulso en el antebrazo late distinto, más hondo. Los dientes, al sonreír, son un poco más largos. La voz de Eberardo ya no reza: solo dice nombres, a veces. Nombres de la aldea. Nombres de los muertos."

    eb_int "{i}(muy bajo, como desde el fondo de un pozo){/i} Mara. Luz. Elena. Perdón."

    kn "No hay perdón. Hay un trámite, y ya lo he firmado."

    show fg sera at right with dissolve

    "Sera me mira en el charco. Se arrodilla a mi lado y me toca la cara. Sus dedos son fríos. No se aparta de los ojos nuevos."

    sera "Ahora eres más tú."

    ke "¿Y eso es bueno?"

    sera "No. Es verdad. Que no es lo mismo."

    ke "{i}(una risa seca){/i} La chica del puente me mira sin asco y sin piedad, y me dice que ahora soy más yo. ¿Sabes lo que es eso? Es el final de la función."

    ke "El sacerdote ha muerto. El inquilino se ha comido la casa. Lo que queda es el demonio."

    sera "¿Y qué demonio?"

    ke "{i}(mirándome en el charco){/i} El que quería ser."

    "El cráter respira. A lo lejos, una silueta gigante se mueve entre las nubes: es solo un Señor Demonio lejano, un rumor, un nombre que no sé pronunciar."

    "Rikarisu. El siguiente capítulo. Pero antes de ir, hay una decisión, y las decisiones son lo único que me queda de oficina."

    menu:
        "¿Qué decides hacer con Sera ante el cráter de Rikarisu?"

        "Quedarte con Sera":
            return "a3_e7_5"

        "Separarte de ella":
            $ a3_rama_final = "separacion"
            "Le dices que el camino es tuyo y que no quieres compañías."
            return "a3_e7_3"

        "Traicionarla":
            $ a3_rama_final = "traicion"
            "La usas como cebo para los cazadores que vienen detrás. Le das a la Coalición lo que quieren: una pista."
            return "a3_e7_3"
