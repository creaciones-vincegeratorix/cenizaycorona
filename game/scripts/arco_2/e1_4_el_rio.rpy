## Arco 2 · Escena 1.4 — El río

label a2_e1_4:
    $ vn_current_scene = "a2_e1_4"
    $ save_name = _("Arco 2 · El río")
    scene bg a2_e1_4 with fade

    "{i}Agua negra. Piedras que se mueven. El frío entra por las botas y sube. Alguien grita lejos.{/i}"
    show fg eberardo_poseido at center with dissolve
    kn "El río muerde. El cuerpo sabe nadar, pero el cuerpo tiene cuarenta años y un saco de huesos prestados y el frío le apaga la voluntad."
    kn "Me arrastro por la corriente, la mula se resiste, la suelto, la pierdo, la oigo relinchar en la orilla mientras el agua me lleva veinte pasos abajo. Me trago el río. El río sabe a hierro y a piedra. Escupo."
    kn "La mula se queda en la orilla de Duran, y Duran, que es honrado, la seguirá para no dejar un animal suelto. Eso me da una hora. Una hora es un expediente entero."
    kn "El cuerpo llora de frío en la orilla opuesta. Yo también, pero por dentro, que es el único sitio donde lloro sin que me vean."

    return "a2_e1_5"
