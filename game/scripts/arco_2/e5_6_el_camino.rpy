## Arco 2 · Escena 5.6 — Opción C: el camino

label a2_e5_6:
    $ vn_current_scene = "a2_e5_6"
    $ save_name = _("Arco 2 · Opción C: el camino")
    scene bg a2_e5_6 with fade

    "{i}La puerta sur, de madera y clavos. El camino de las salinas, blanco bajo la luna. Un viento que huele a sal y a lejía.{/i}"
    show fg eberardo_poseido at center with dissolve
    kn "La puerta sur es la puerta de los que no tienen nada que perder. La guardia es un viejo que dormita y un perro que no ladra. Salgo sin pagar el portazgo, porque el portazgo se paga con la cara y yo ya no tengo una cara que valga."
    kn "El camino de las salinas es una lengua blanca entre colinas, y el viento trae un olor a sal y a lejía que me hace lagrimear, y el cuerpo lagrimea, o yo, o los dos. Ashwick se queda atrás con sus luces y sus gritos y su cartel con mi cara."
    kn "La recompensa es de cincuenta coronas. La recompensa es de veinticinco muerto. La recompensa es un papel. El papel no camina. Yo sí."
    kn "Apunta: la luna nueva, el barco, la luna nueva, el barco. La luna nueva es en cuatro días. El barco es de Corvin."
    kn "El barco cruza al Continente Demoníaco, al puerto de Kurasuma, donde los demonios comercian con la raza del mar y donde nadie pregunta por un sacerdote con cara de cartel. Apunta. Que es lo que hago."

    return "a2_e6_1"
