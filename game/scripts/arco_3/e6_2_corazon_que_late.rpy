label a3_e6_2:

    $ vn_current_scene = "a3_e6_2"
    $ save_name = _("Arco 3 · El corazón que late")

    scene bg a3_e6_2 with fade
    show fg sera at center with dissolve

    "Sera mata al demonio menor. Lo hace rápido, con un golpe de espada en la nuca, sin sufrimiento."

    "Lo hace con una ternura que duele: le acaricia la cabeza antes, y el demonio se queda quieto, como si entendiera. Después, saca un cuchillo corto y abre el pecho."

    "El corazón es pequeño, del tamaño de un puño. Late. Late en la mano de Sera como un animal capturado. La sangre es negra y espesa, y huele a cobre y a ozono, y brilla con un resplandor azul."

    sera "El corazón y la sangre. Nada más. La carne no. La carne es solo carne."

    ke "{i}(mirando){/i} Late."

    sera "Late. Late hasta que lo tragues. Y entonces deja de latir en él y empieza a latir en ti. Eso es lo que dicen."

    "Me da un cuenco de barro con la sangre. Es densa, como miel. El corazón lo sostiene ella, con los dedos manchados."

    sera "No te voy a obligar. Si lo haces, lo haces. Si no, lo entierro y seguimos. Pero no te voy a mirar igual."

    sera "No te voy a mirar con asco, te lo prometo. Te miraré con curiosidad, como al principio. Eso no cambia."

    menu:
        "¿Devorar el corazón y la sangre del demonio?"

        "Devorar":
            $ vn_devoro_demonio = True
            return "a3_e6_3"

        "No devorar":
            $ vn_devoro_demonio = False
            return "a3_e6_4b"

        "Pedirle a Sera que lo haga por ti":
            $ vn_devoro_demonio = False
            return "a3_e6_4a"
