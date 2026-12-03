## Arco 2 · Escena 4.4 — Opción B: Devorar

label a2_e4_4:
    $ vn_current_scene = "a2_e4_4"
    $ save_name = _("Arco 2 · Opción B: Devorar")
    scene bg a2_e4_4 with fade

    $ vn_devoro_garm = True

    "{i}Detrás del corral, entre el pescado podrido. El garm, herido de muerte por los aventureros. La gente corre. El corazón, todavía latiendo.{/i}"
    show fg eberardo_poseido at center with dissolve
    kn "Los aventureros lo han hecho bien, para ser F y D: lo han acorralado, lo han herido, lo han dejado con la cadena enrollada en las patas y con la barriga abierta de un lado."
    kn "No lo rematan, porque rematar es trabajo de un C y los C no han llegado. Se quedan a diez pasos, jadeando, diciendo que vienen los C, que vayan ellos, que el mérito es de los que pegan y el pago es de los que rematan. El garm tiembla."
    kn "El corazón asoma, oscuro, grande, latiendo como un tambor de pueblo."
    kn "Y yo voy. Voy yo, o voy el cuerpo, o va la palabra."
    kn "Me agacho entre los puestos, con las manos en la sangre, y el corazón está caliente, y el olor es de cobre y de mar y de algo más, algo que no tiene nombre y que me abre la boca por dentro. El arte prohibido no se dice: se hace."
    kn "Devorar es comer el corazón y la sangre de un demonio para absorber su poder."
    kn "El garm no es un demonio, es un monstruo, un bicho, un animal con mal humor, y por eso el arte no encaja, no encaja del todo, se queda a medias, como una llave en una cerradura que no es. Pero entra algo."
    kn "Entra un calor, un latido que no es el mío, un zumbido en los huesos. La sangre me sabe a hierro y a pan. Me sabe a un almuerzo que no he comprado. Me sabe a pecado, que es el único sabor que no se puede fingir."
    "{i}(una voz, muy lejos, muy débil){/i}"
    eb_int "No. No. No. Hijo. No."
    kn "Lo sé. Lo sé, padre. Lo sé. Lo sé y lo hago. Lo hago porque el cuerpo tiene hambre y el hambre no reza. Lo hago porque la caravana no espera y el sur está lejos y las cincuenta coronas están en una pared."
    kn "Lo hago porque soy un monstruo y los monstruos comen. Lo hago y me asqueo, me asqueo de una manera limpia, como un espejo, y eso es lo peor: que me asqueo y sigo."
    kn "El cuerpo se dobla. Los dos dedos trazan la cruz al revés, sola, y la luz negra sale, no la luz de la Iglesia, otra, una luz que no ilumina, que roe. El corazón se encoge. La sangre se seca en mis dedos."
    kn "Los aventureros gritan a lo lejos, que viene el C, que venga, que lo remate él. Me levanto. La boca me huele a monstruo. El cuerpo, por dentro, tiene más maná del que ha tenido nunca, y el maná quema, y el maná pide más."

    return "a2_e4_5"
