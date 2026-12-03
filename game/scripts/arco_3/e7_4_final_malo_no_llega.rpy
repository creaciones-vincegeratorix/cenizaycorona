label a3_e7_4:

    $ vn_current_scene = "a3_e7_4"
    $ save_name = _("Arco 3 · Final Malo: Sera no llega a tiempo")

    scene bg a3_e7_4 with fade

    "El final malo no tiene una escena larga. Tiene una escena corta y un silencio."

    "Los cazadores que salieron de Puerto Viento, los del puente, los de la red de la Coalición, llegan al alto de Gaslow con una jaula de hierro y seis hombres más."

    "El jefe joven, el de la armadura de escamas, los lidera. Y esta vez no traen una oferta. Traen una orden."

    if a3_rama_final == "traicion":
        "Estás junto a la jaula, con la bolsa de oro, y ella está dentro."
    elif a3_rama_final == "ataque":
        "Estás solo en un risco, con la espalda al cráter, sin nadie que te cubra las espaldas tras haberla atacado."
    else:
        "Estás solo en un risco, con la espalda al cráter."

    "Los cazadores no gritan. No hacen discursos. Los hombres que trabajan para la Coalición no hacen discursos: hacen trámites."

    show fg eberardo_poseido at center with dissolve

    "Te rodean. El jefe te mira con los ojos de un hombre que ha hecho esto muchas veces."

    "El jefe" "Eberardo de Liria. La Coalición te reclama."

    ke "Ya no soy Eberardo."

    "El jefe" "Entrégate."

    "No te entregas. Nadie se entrega dos veces. Sacas la espada del cuerpo de Eberardo —la espada que no sabes usar— y la sostienes como se sostiene un formulario que no entiendes."

    "Los cazadores ríen. La primera lanza te atraviesa el muslo. La segunda te abre el brazo. No describo el resto."

    scene black with fade

    "Se oyen golpes, un grito del jefe, el sonido de una jaula que se abre. Y después, nada."

    scene bg a3_e7_4 with fade

    if a3_rama_final == "traicion":

        show fg sera at center with dissolve

        "Cuando la jaula se abre, Sera está dentro, viva, con las manos atadas y la boca tapada. La han traído como trofeo."

        "El jefe, que no es un sádico, es un hombre de negocios, la suelta. Le da una espada. Le da la oportunidad de «redimir su nombre»: que mate al monstruo que la engañó. Es el protocolo. Es el trámite."

        "Sera no lo hace. Sera mira el cuerpo de Kazuki en el suelo. Sera ve la bolsa de oro. Sera entiende."

        "Y Sera, que ha mirado sin asco y sin piedad, por primera vez mira con algo que no sé nombrar. No es odio. Es un cansancio que le baja por la cara y le llega a los pies."

        "Es el cansancio de la mujer que se agarró al primer espejo que no la devolvió asco."

        "Se queda de pie. No se arrodilla. El jefe se acerca y le dice algo que no oímos. Sera levanta la espada y se la clava al primero que se mueve."

        hide fg sera with dissolve

        "Dos cazadores la derriban. Tres. Cuatro. La última imagen no es de ella: es del cielo de Gaslow, verde y bajo, con un cuervo de tres ojos que pasa por encima y cuenta. Y cuenta. Y cuenta. Y no termina."

        "Silencio. El viento. El cráter respira. Dos cuerpos en un risco de ceniza. Nadie los entierra. Nadie los reclama. La recompensa se paga a medias."

        "El jefe se limpia las manos y dice: «Un trámite menos». Y se va."

        "Sera no llegó a tiempo. O llegó demasiado tarde. Da igual: el resultado de los trámites que no se firman a tiempo es siempre el mismo. El final malo no es una muerte. Es una mesa vacía con dos sillas."

    else:

        "La última imagen es del cielo de Gaslow, verde y bajo, con un cuervo de tres ojos que pasa por encima y cuenta. Y cuenta. Y cuenta. Y no termina."

        "Silencio. El viento. El cráter respira. Nadie entierra el cuerpo. Nadie lo reclama. El jefe se limpia las manos y dice: «Un trámite menos». Y se va."

        "Sera no te alcanzó. Sera se quedó en la colina, viendo cómo te rodeaban, con la espada en la mano y los pies de piedra. No huyó. No te salvó. Se quedó. Eso también es un final."

    return "final_malo_3"
