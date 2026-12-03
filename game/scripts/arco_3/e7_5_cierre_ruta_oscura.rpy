label a3_e7_5:

    $ vn_current_scene = "a3_e7_5"
    $ save_name = _("Arco 3 · Cierre de la ruta oscura")

    scene bg a3_e7_5 with fade
    show fg sera at center with dissolve

    "El cierre no es un banquete: es una tienda de campaña, un fuego azul y dos personas que no se deben nada y se deben todo."

    "Sera cocina una raíz. Yo leo las vetas de maná del suelo. No hablamos del banquete. No hablamos de los cazadores. No hablamos del cráter."

    "Hablamos de una cosa pequeña, de una receta, de un nombre Migurd que no traducimos. Es la primera noche en meses que no cuento vigas."

    "Antes de dormir, Sera se sienta a mi lado y me mira los ojos nuevos."

    sera "¿Me ves a mí?"

    ke "Te veo el pulso. Te veo el miedo. Te veo que no me mientes cuando dices que duermes."

    sera "¿Y qué más?"

    ke "Te veo que te estás quedando. Que no sabes por qué. Que te das asco por quedarte."

    sera "{i}(una pausa, una sonrisa rota){/i} Eso también es verdad."

    ke "¿Y me lo dices?"

    sera "Te lo digo porque te debo una verdad. Me diste tu cara sin máscara. Lo que trajiste del otro mundo. Me lo diste sin pedir piedad, y yo te doy esto: me quedo. Me quedo y no sé por qué. Y eso es lo más parecido a una verdad que tengo."

    "Se queda dormida contra mi hombro. Yo no duermo. Miro el cráter, que respira rojo en la oscuridad. Miro la marca oscura en mi brazo."

    "Miro a la mujer que me mira sin asco y sin piedad, y pienso que eso no es amor: es una coincidencia de monstruos."

    "Los dos somos monstruos. Los dos contamos vigas. Los dos estamos en una casa que no es nuestra, comiéndonos la pared. Y en lugar de parar, nos sentamos a la mesa y pedimos más."

    show fg eberardo_poseido at left with dissolve
    show fg sera at right with dissolve

    "Al alba, rumbo a Rikarisu. La Coalición sigue detrás. Vorgath espera delante."

    "Y yo, que era un oficinista muerto con cinco cadáveres en el expediente, camino hacia un trono que no quiero, con una espada que no sé usar y una aliada que no sé cuidar. Es un trámite. Los trámites no se hacen solos."

    ke "Vamos, Sera."

    sera "Vamos."

    hide fg eberardo_poseido with dissolve
    hide fg sera with dissolve

    "Caminan. El cráter respira. El cielo de Gaslow se pone verde. Un cuervo de tres ojos los sigue, contando."

    $ vn_cuerpo = "demonio_mayor"
    $ vn_voz = "kazuki"
    $ vn_aliada = "sera"
    $ vn_ruta = "oscura"

    return "arco_4"
