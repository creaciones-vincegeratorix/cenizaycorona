## Arco 2 · Escena 1.2 — El vado, decisión

label a2_e1_2:
    $ vn_current_scene = "a2_e1_2"
    $ save_name = _("Arco 2 · El vado, decisión")
    scene bg a2_e1_2 with fade

    "{i}El río, bajo y rápido. Piedras redondas. La espuma. Un sauce desmochado con una tela blanca, la marca de los curanderos.{/i}"
    show fg eberardo_poseido at center with dissolve
    kn "El vado es un embudo. Si cruzo por aquí, el agua me llega a la cintura y el cuerpo tiembla, porque el cuerpo tiene frío y el cuerpo tiene miedo y el cuerpo tiene recuerdos de ahogados."
    kn "Si cruzo por la carretera, Duran me alcanza antes del mediodía. No hay una opción buena. Hay una opción con un trámite y otra con dos."
    kn "En la rama del sauce, la tela blanca. La señal de la Iglesia: una cruz de dos ramas, la que usan los sanadores para decir {i}por aquí pasó uno de los nuestros, no lo piséis{/i}. El cuerpo de Eberardo la conoce."
    kn "La conoce tanto que, cuando me acerco, la mano derecha se levanta sola y traza el signo en el aire: palma afuera, dos dedos bajos, la cruz. Lo hace sin preguntar. Lo hace como quien firma."

    menu:
        kn "No hay una opción buena. Hay una opción con un trámite y otra con dos."

        "Dejar la señal de la Iglesia en el sauce y desviar el rastro hacia la ermita.":
            return "a2_e1_3"

        "No dejar nada. Hundirse en el río y cruzar a nado por debajo del vado.":
            return "a2_e1_4"
