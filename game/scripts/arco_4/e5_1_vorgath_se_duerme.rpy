label a4_e5_1:
    $ vn_current_scene = "a4_e5_1"
    $ save_name = _("Arco 4 · Vorgath se duerme solo")
    scene bg a4_e5_1 with fade

    "{i}Capítulo 5 — La puñalada.{/i}"

    "{i}Ocho meses después. Vorgath ha empezado a llamar a Kazuki \"mi confesor\", que es el apodo más feo y más útil que le han puesto nunca.{/i}"

    "{i}Vorgath se encierra con él a solas en el salón del cráter, a media tarde, sin guardia, porque a Vorgath le gusta jugar al hombre que no tiene miedo y porque los que juegan a no tener miedo acaban sin guardia.{/i}"

    show fg eberardo_poseido at left with dissolve
    show fg vorgath at right with dissolve

    "{i}Recostado en el trono de hueso, con los ojos entrecerrados, Vorgath murmura.{/i}"

    vorgath "Cuénteme la de la soga, padre. La de la soga me gusta."

    kn "La de la soga. La de mi propia muerte. Se la he contado tres veces y le sigue gustando. Anoto: a la gente le encanta la muerte ajena mientras tiene la copa llena."

    "{i}Sera entra a traer vino. Sera sirve a Vorgath. Sera se queda de pie detrás del trono, en el sitio de siempre, con la jarra en las dos manos.{/i}"

    "{i}Kazuki cuenta. Cuenta la soga, cuenta la sala, cuenta el último café que sabe a agua caliente y a papel. Y mientras cuenta, la mano de Sera baja la jarra y sube otra cosa.{/i}"

    ke "...y el guardia me dijo que su hija tenía ocho años, y yo no supe qué contestarle, y le contesté que no pasaba nada, que en aquel sitio todos decíamos cosas que no venían a cuento..."

    if vn_pacto_corte == "viejos":
        "{i}La puñalada nunca llega a salir.{/i}"
        "{i}El espía de los Viejos llegó antes que el vino. Mientras Vorgath se ríe despacio de la última fábula, las puertas de obsidiana se abren sin ruido y cuatro guardias del cráter cierran el círculo.{/i}"
        vorgath "Qué lástima, padre. Los Viejos siempre venden más barato de lo que cobran."
        hide fg vorgath with dissolve
        hide fg eberardo_poseido with dissolve
        scene black with fade
        return "final_malo_4"

    "{i}El sonido.{/i}"

    "{i}Un solo sonido: la espada entrando por debajo de la escápula izquierda, en el hueco que solo conoce quien ha desollado animales toda la vida o ha sido aventurera rango S.{/i}"

    "{i}Vorgath abre la boca, con una cara de sorpresa de niño.{/i}"

    vorgath "Ah."

    hide fg vorgath with dissolve
    hide fg eberardo_poseido with dissolve

    return "a4_e5_2"
