## Arco 2 · Escena 4.5 — Convergencia: el después

label a2_e4_5:
    $ vn_current_scene = "a2_e4_5"
    $ save_name = _("Arco 2 · Convergencia: el después")
    scene bg a2_e4_5 with fade

    "{i}El mercado, con el garm muerto y los aventureros discutiendo. Dagna, con la libreta. Una bolsa de recompensa que se reparte.{/i}"
    show fg eberardo_poseido at left with dissolve
    kn "El garm muere, como mueren todos: por muchos y por tarde. Los aventureros se reparten el mérito y la bolsa del gremio, y Dagna anota quién ha pegado y quién ha cobrado."
    kn "Yo estoy en un rincón, con las manos limpias o con las manos manchadas, según la ruta, pero con la misma boca: amarga, pesada, llena de algo que no es mío. El cuerpo está más caliente."
    kn "Las ojeras, que ya eran de Eberardo, ahora son de Eberardo y mías. El cuerpo, por dentro, tiene un hilo de maná que antes no tenía, un hilo oscuro, un hilo que no reza."
    kn "El hombre de los dientes de oro se acerca. Me mira. Me mira de una manera nueva, de la manera en que se mira a un hombre que ha hecho algo que no se le supone."
    "Oro" "Te he visto por el gremio y por la plaza. ¿Tú eres el cura del cartel?"
    ke "Yo soy Tomás. Sanador del camino."
    "Oro" "El camino no cura. El camino mata. Los curas curan. Los carteles cuelgan. Y tú cuelgas, Tomás. Cuelgas de una pared del gremio con cara de Eberardo. Lo sé. Lo sé desde ayer."
    "Oro" "Lo he sabido desde ayer y he esperado, porque cincuenta coronas se comparten o se cobran, y yo quiero cobrar."
    kn "Apunta. El de los dientes de oro. Apunta la hora. Apunta la plaza. Apunta la garganta. Apunta. Que es lo que hago: apuntar. El de los dientes de oro no va a cobrar nada."
    "Oro" "¿No? ¿Y qué vas a hacer, cura?"
    "{i}(sonriendo){/i}"
    ke "Curarte. Y después, que nos pille confesados."
    kn "El cuerpo se me adelanta."
    kn "La mano derecha traza la cruz, la luz sale, la luz cálida, la luz de la Iglesia, y la cura entra en el oro, y el oro se queda quieto, y yo le cojo la bolsa con la otra mano, la que no reza, y me la meto en la alforja."
    kn "El de los dientes de oro se desmaya de alivio y de miedo, y yo me voy entre la gente, con dos bolsas y un sabor a monstruo en la boca. El gremio me busca. El oro me busca. La recompensa me busca. La bestia, por lo menos, ya no."

    return "a2_e5_1"
