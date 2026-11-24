label a4_e6_1:
    $ vn_current_scene = "a4_e6_1"
    $ save_name = _("Arco 4 · Lo que hay que hacer antes")
    scene bg a4_e6_1 with fade

    "{i}Capítulo 6 — La transposición.{/i}"

    "{i}La Transposición no es un hechizo: es un hambre. Eso es lo que Vorgath no llegó a contar y que Kazuki intuye porque ya lo ha sentido, porque ya lo ha hecho antes, con otros nombres, en otra lengua, cuando se comió el corazón del garm en el camino.{/i}"

    show fg eberardo_poseido at left with dissolve
    show fg sera at right with dissolve

    "{i}Sera sostiene todavía la espada en la mano.{/i}"

    sera "¿Y ahora?"

    menu:
        "{i}Lo que hay que hacer antes del ritual.{/i}"

        "Devorar antes del ritual (cumplir el hambre).":
            $ vn_a4_devoro_vorgath = True
            $ vn_devoro_demonio = True

            ke "Ahora toca comer."

            "{i}Lo que pasa después se narra por la luz, por el humo y por el silencio del cráter. No hay escena del banquete: hay una boca, hay un hambre vieja, hay dos personas que se miran hacer una cosa que no se hace y que sin embargo ya habían hecho antes, la primera vez sin saberlo y esta vez sabiendo.{/i}"

            kn "Interesante la cuestión de los límites. Interesante que el límite no esté en el acto, que el acto es un trámite más, sino en el momento en que uno decide que el acto es un trámite y ya no le tiembla la mano. A la primera vez me tembló. Ahora no."

        "Iniciar la Transposición sin devorar antes (saltar el hambre).":
            $ vn_a4_devoro_vorgath = False

            ke "No hace falta comer más. El recipiente ya está vacío; solo faltan los nombres."

            "{i}Sera frunce el ceño, mirando el cuerpo enorme de Vorgath que todavía desprende vapor de maná. Los Ojos Demoníacos me advierten que el hilo del muerto aún no ha sido digerido, pero ignoro la advertencia y me arrodillo directamente ante él.{/i}"

    hide fg sera with dissolve
    hide fg eberardo_poseido with dissolve

    return "a4_e6_2"
