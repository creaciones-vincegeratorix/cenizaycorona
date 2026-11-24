label a4_e2_2:
    $ vn_current_scene = "a4_e2_2"
    $ save_name = _("Arco 4 · Rikarisu")
    scene bg a4_e2_2 with fade

    "{i}Se llega por un camino en espiral que baja por la pared interior del cráter. Abajo, la ciudad: torres de obsidiana torcidas como velas a medio derretir, puentes que van de un lado a otro sin tocar el suelo, un lago de algo que brilla y que no es agua.{/i}"

    "{i}Y en el centro, el castillo del antiguo emperador Kishirika, enorme, hueco, con las ventanas como ojos.{/i}"

    show fg eberardo_poseido at left with dissolve

    kn "Interesante la cuestión del castillo. Un castillo se construye para defenderse y este está construido para que lo miren. Todo en este mundo está construido para que lo miren."

    kn "Incluso las calaveras del camino. Incluso yo, que llevo un cuerpo prestado y unos cuernos nuevos y que camino por aquí como si supiera a dónde voy."

    "{i}El mercado de Rikarisu es la mitad de la ciudad. Puestos de sangre seca en barras, ojos en frascos, contratos escritos en piel. Nadie vende comida: la comida se caza o se roba.{/i}"

    show fg sera at right with dissolve

    "{i}Sera habla bajito, sin detener el paso.{/i}"

    sera "Aquí no preguntes por el precio. Aquí el precio te pregunta a ti."

    kn "Anoto. Anoto porque anotar es lo único que me queda del otro mundo. Anoto: la fila, otra vez, la fila."

    kn "Hay una cola para entrar al castillo. Hay una cola para morir. Hay una cola para todo. Al final todo el mundo hace la misma fila y se llama de distintas maneras."

    hide fg sera with dissolve
    hide fg eberardo_poseido with dissolve

    return "a4_e2_3"
