## Arco 2 · Escena 6.4 — Puerto Ceniza

label a2_e6_4:
    $ vn_current_scene = "a2_e6_4"
    $ save_name = _("Arco 2 · Puerto Ceniza")
    scene bg a2_e6_4 with fade

    "{i}El puerto. Barcas, redes, gaviotas. El olor a pescado, a brea, a sal. Un barco de dos palos, con la bandera de nadie. El mar, que es un techo sin muros.{/i}"
    show fg eberardo_poseido at left with dissolve
    kn "Puerto Ceniza no es un puerto. Es una herida en la costa, con un muelle de madera podrida, una aduana que no aduana y un faro que no alumbra."
    kn "Los barcos entran y salen con la marea, y la marea se lo traga todo: los impuestos, los nombres, los muertos. El barco de Corvin es de dos palos, con la vela remendada y la bandera de nadie, que es la bandera que más se usa."
    kn "El mar está quieto, una lámina gris con un borde blanco, y por encima del mar, al este, el Continente Demoníaco, que es un monte oscuro que flota en el horizonte, el monte que no es un monte, la tierra de los que no rezan."
    corvin "¿Listo? Tres días hasta Zanto; de allí buscas barco al otro continente. El mar no perdona, pero cobra poco. Y cuando lleguemos, no me busques para volver. Los que cruzan no vuelven. Los que vuelven son los que no cruzaron del todo."
    kn "Apunta. Tres días hasta Zanto, y después el monte del este. El cruce. El fin de los nombres. Apunta. Porque al otro lado no hay carteles. Al otro lado no hay recompensas."
    kn "Al otro lado hay una raza que tiene los ojos de ver el maná y las mentiras, y hay una civilización con hambre y jerarquía, y hay un Señor Demonio que guarda un secreto que se parece a mí. Apunta."
    kn "Que el sur es largo y el mar es más largo, y yo, por fin, no soy un expediente: soy un pasajero."
    kn "Subo al barco. El barco se balancea. El cuerpo se marea, o yo, o los dos."
    kn "El esclavo al que curé me mira desde el muelle, con la pierna ya cerrada, y levanta la mano, y yo le devuelvo el gesto con la mano que reza, la que cura, la que roba, la que firma. El barco se aleja."
    kn "Ashwick se queda atrás, con su cartel y su plaza y su soga. La luna nueva sigue sin verse. El mar sube."
    kn "En la borda, una mujer con una espada al costado está de pie, mirando el horizonte del este, con el pelo suelto y la ropa de viaje. No me mira. No se mueve."
    kn "Es la primera persona que he visto en tres días que no me mira con hambre ni con miedo. Eso es raro. Eso es un trámite nuevo. Me acerco, despacio, con las manos donde se vean."
    ke "Buenas."
    "{i}(sin girarse){/i}"
    "Mujer" "No son buenas. Son las que hay."
    ke "¿Vas al este?"
    show fg sera as fg_sera at right with dissolve
    "{i}(por fin, se gira; tiene una cicatriz que le cruza la cara, de la sien a la barbilla, y unos ojos que han visto algo que no se puede contar){/i}"
    "Mujer" "Voy. ¿Y tú, padre? ¿También huyes?"
    ke "No huyo. Voy al este. Que es distinto."
    "{i}(una sonrisa que no le llega a los ojos){/i}"
    "Mujer" "Para los que vamos al este, es lo mismo."
    kn "No dice su nombre. Se queda mirando el agua, como quien ya ha gastado todos los nombres que tenía."
    kn "Yo me quedo mirando cómo el horizonte se traga Ashwick, y el cuerpo, por dentro, reza una vez más, una oración corta, de esas que se dicen cuando ya no se espera nada. El mar no responde. El mar nunca responde. El mar solo cobra."

    $ vn_cuerpo = "eberardo"
    $ vn_voz = "kazuki"
    $ vn_aliada = "ninguna"
    $ vn_ruta = "oscura"
    $ vn_humanos = "en_guerra"
    return "arco_3"
