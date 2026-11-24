label a3_e7_3:

    $ vn_current_scene = "a3_e7_3"
    $ save_name = _("Arco 3 · La separación")

    scene bg a3_e7_3 with fade

    if a3_rama_final == "traicion":

        "La traición es más corta: una nota, un rastro de sangre, una reunión con el jefe de la Coalición en un puente de Gaslow."

        "Le das el rastro de Sera a cambio de que te dejen cruzar el cráter. El jefe te da una bolsa de oro y una palmada en el hombro."

        "Te dice «buen trabajo». Te dice «era un monstruo, pero monstruos útiles». No te da las gracias. No hace falta: el oro ya es una manera de dar las gracias."

    else:

        show fg sera at center with dissolve

        "El camino es largo y el silencio más largo. Sera no discute. Recoge su espada, mira al cráter, y se va en dirección contraria."

        "No dice adiós. No dice nada. Camina con la capa de la Grifo ondeando y no se vuelve."

        hide fg sera with dissolve

        "Y tú, que la has mirado sin asco, te quedas solo con tu mirada nueva, que ve mentiras pero no sabe leer la tuya."

        "Ella no se va del todo. Te sigue a distancia, como una sombra que no ha decidido si salvarte o mirar."

    return "a3_e7_4"
