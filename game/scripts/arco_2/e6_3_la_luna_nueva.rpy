## Arco 2 · Escena 6.3 — La luna nueva

label a2_e6_3:
    $ vn_current_scene = "a2_e6_3"
    $ save_name = _("Arco 2 · La luna nueva")
    scene bg a2_e6_3 with fade

    "{i}El camino de las salinas, de noche. La luna nueva, que no se ve. El viento blanco. La caravana de Corvin, con los toldos bajos, o el muro ya atrás.{/i}"
    show fg eberardo_poseido at center with dissolve
    kn "No confié en Balo. Esa es la decisión que se anota. Balo es una sonrisa y una trampilla y una guardia comprada, y el que confía en Ashwick lo paga con el cuello."
    kn "Así que me voy por la luna nueva, con la caravana o con la espalda, pero me voy. La luna nueva no se ve: es la noche más negra del mes, la que los contrabandistas usan para lo que no se declara."
    kn "El camino de las salinas brilla un poco, blanco sobre negro, como un hueso bajo la piel. El viento huele a sal y a lejía. El cuerpo, por dentro, está más tranquilo desde que salimos de la ciudad. El pozo sigue ahí, pero no pide tanto."
    kn "O quizá es que ya no le hago caso."
    kn "En la caravana, los esclavos van atados a la viga de atrás. Corvin me mira pasar y me hace un gesto con la cabeza, que es el gesto de los que se aliaron por conveniencia y se respetan por miedo. Los esclavos me miran."
    kn "Uno de ellos tiene una herida en la pierna que se le ha infectado, y yo paso de largo, porque curar a un esclavo es un gasto y un gasto es un pozo, y el pozo ya está lleno de sombras. Pero el esclavo me dice, bajito:"
    "Esclavo" "Padre. Padre, la pierna."
    kn "Apunta. El esclavo. La pierna. La infección. El gasto. El pozo. Apunta."
    show fg eberardo at center with dissolve
    kn "Lo curé. Lo curé porque el cuerpo se me adelanta y la luz sale y el esclavo llora y Corvin se ríe y dice: {i}eres un negocio ruinoso, Tomás{/i}. Es verdad. Soy un negocio ruinoso. Un negocio que pierde dinero y gana heridas."
    kn "Un negocio que no sabe decir que no a una pierna, y que dice que sí a todo lo demás."

    return "a2_e6_4"
