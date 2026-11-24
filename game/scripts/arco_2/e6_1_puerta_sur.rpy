## Arco 2 · Escena 6.1 — La puerta sur, la confianza

label a2_e6_1:
    $ vn_current_scene = "a2_e6_1"
    $ save_name = _("Arco 2 · La puerta sur, la confianza")
    scene black with fade
    centered "{size=34}{b}Capítulo 6 — Rumbo al sur{/b}{/size}"
    scene bg a2_e6_1 with fade

    "{i}Una taberna del camino, a media jornada de Ashwick. Un tratante de contrabando con una sonrisa de malas intenciones. Unos escaladores de muro. Una caravana.{/i}"
    show fg eberardo_poseido at left with dissolve
    kn "Hay tres maneras de salir de Ashwick con vida: la caravana de Corvin, que sale con la luna nueva y se paga con el servicio; el muro, que se sube con cuerda y con la espalda; y el amigo, que te lleva por un camino que no está en los mapas."
    kn "El amigo es un tratante de contrabando que me encuentra en la taberna del camino, con una sonrisa que le queda grande y una bolsa que suena a monedas de otros. Se llama Balo."
    kn "Balo dice que tiene un barco que no es de Corvin, un barco que zarpa mañana, no en cuatro días, y que me lleva por la mitad de precio, porque un sacerdote es un cliente fácil y un alma agradecida. Balo dice que su primo es el capitán."
    kn "Balo dice que la guardia del puerto es de su familia. Balo dice que confíe."
    balo "Confía, padre. El sur es de los que confían. Los que no confían se quedan en Ashwick, y en Ashwick los carteles cuelgan."

    menu:
        kn "Hay tres maneras de salir de Ashwick. Solo dos no terminan en una soga."

        "Confiar en Balo. Subir a su barco.":
            return "a2_e6_2"

        "No confiar. Unirse a la caravana de Corvin, que sale con la luna nueva.":
            $ vn_trato_corvin = True
            return "a2_e6_3"

        "No confiar. Subir el muro solo, de noche, con una cuerda.":
            return "a2_e6_3"
