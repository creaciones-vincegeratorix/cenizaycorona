## Arco 2 · Escena 4.2 — Lo que se despierta

label a2_e4_2:
    $ vn_current_scene = "a2_e4_2"
    $ save_name = _("Arco 2 · Lo que se despierta")
    scene bg a2_e4_2 with fade

    "{i}El rincón del mercado, detrás de los puestos de pescado. El garm pasa a diez pasos. Huele a sal y a sangre.{/i}"
    show fg eberardo_poseido at center with dissolve
    kn "Esto no estaba en el plan. El plan era: caravana, sur, mar, nombres nuevos, trámites. El plan no incluye una arte prohibida que no domino."
    kn "Pero el cuerpo se ha quedado quieto, y en la quietud del cuerpo hay una palabra que no es de Eberardo y no es mía, una palabra que sabe a sangre y a bronce, y la palabra es: {i}devorar{/i}. No la digo yo."
    kn "La dice el cuerpo, o la dice algo que está por debajo del cuerpo, algo que vino conmigo cuando crucé el umbral y que ha estado dormido, esperando a que algo muera cerca."
    kn "El garm pasa a diez pasos. La cadena arrastra. Un guardia le clava una lanza en el flanco y el garm se gira y se lo lleva por delante. Sangre."
    kn "Sangre de monstruo, que es más oscura que la humana y sabe más fuerte, lo noto desde aquí, la noto en la boca como si hubiera bebido. El cuerpo se inclina. La mano se abre. Los dos dedos bajan. No. No es la cruz. Es otra cosa. Es un gancho."

    menu:
        kn "El garm sangra a diez pasos y la ciudad entera está mirando hacia el mercado."

        "Usar el caos para escapar con la caravana de Corvin, que sale esa noche.":
            $ vn_trato_corvin = True
            return "a2_e4_3"

        "Probar el arte prohibido: Devorar.":
            $ vn_devoro_garm = True
            return "a2_e4_4"
