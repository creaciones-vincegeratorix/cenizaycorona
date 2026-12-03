label a3_e5_1:

    $ vn_current_scene = "a3_e5_1"
    $ save_name = _("Arco 3 · La carretera de ceniza")

    scene bg a3_e5_1 with fade
    show fg sera at right with dissolve

    "Salimos de Puerto Viento por la carretera de ceniza, que es una cinta gris que serpentea entre colinas de escoria."

    "El paisaje no es feo: es honesto. No hay árboles que mientan, no hay prados que finjan. Hay piedra, hay sal, hay un cielo bajo que aprieta como una mano."

    "Sera camina delante, con la espada al hombro. Yo camino detrás, con las manos en los bolsillos de Eberardo."

    kn "El Continente Demoníaco no es un infierno. Es un despido. Es un paisaje que ha sido despedido de la belleza y ha decidido no fingir."

    kn "Aquí no hay hadas, no hay bardos, no hay profecías. Hay apetito. Hay una ley que no está escrita porque no hace falta: el fuerte come, el débil es comido."

    kn "Y en medio, los que caminan, como nosotros, que no son ni una cosa ni otra y que, por tanto, son el plato."

    "Al segundo día, nos cruzamos con un enjambre. Son demonios menores, del tamaño de un perro, con las bocas en el pecho. Vienen por la carretera en manada, huyendo de algo."

    show fg eberardo_poseido at left with dissolve

    "Sera levanta la espada. Yo levanto las manos. El cuerpo de Eberardo sabe una cosa que yo no: la magia sagrada que quema."

    "La suelto, y una luz tibia sale de las palmas, la luz de curar, y los demonios menores chillan y se apartan. No los mata: los espanta."

    "Es la primera vez que el cuerpo usa su magia contra algo que no es un hombre. La voz de Eberardo grita. No es un grito de dolor: es un grito de lamento."

    eb_int "{i}(desde dentro, ahogado){/i} No... esto no... esto es sagrado..."

    ke "Sagrado. Claro. Todo lo que quema es sagrado si lo hace la mano correcta."

    hide fg eberardo_poseido with dissolve

    sera "{i}(sin volverse){/i} Tu cuerpo se queja."

    ke "Mi cuerpo reza. Es distinto."

    sera "¿Te molesta?"

    ke "Me molesta que lleve cuarenta años rezando y no haya aprendido a callarse."

    "Esa noche, Sera me enseña la postura de la espada. No sé pelear, pero el cuerpo de Eberardo tiene reflejos: el de curar, el de esquivar, el de arrodillarse."

    "Aprendo a tener la espada baja, a no mirar los ojos del enemigo, a respirar."

    "Sera dice que no sirvo para mago-espadachín, pero que sirvo para algo peor: para aguantar. «Aguantar es el noventa por ciento», dice. «El otro diez es saber cuándo no aguantar más»."

    return "a3_e5_2"
