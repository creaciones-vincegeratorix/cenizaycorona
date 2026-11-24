################################################################################
## Escena 2.2 — La marca de sangre

label a6_e2_2:
    $ vn_current_scene = "a6_e2_2"
    $ save_name = _("Arco 6 · La marca de sangre")
    scene bg a6_e2_2 with fade

    "{i}Visita a un distrito esclavizado. La marca en la muñeca izquierda no duele y no caduca.{/i}"

    show fg kazuki_en_vorgath at center with dissolve

    "Hombre marcado" "{i}(de rodillas, con voz de funcionario){/i} Padre. El turno del río es a las cuatro y el del puente a las siete. ¿Hoy toca río o puente?"

    kn "Turnos. Le llaman turnos."

    "{i}Un niño pasa corriendo con un cubo. No mira al señor del mundo. Ese es el triunfo: que un niño con un cubo no mire al monstruo porque el monstruo ya es el clima.{/i}"

    kn "Interesante lo del clima. Uno puede odiar a un hombre, pero no se puede odiar al clima. El clima se aguanta. El clima se le pone uno la capa y sigue y ya."

    kn "Yo quería que me odiaran. Resulta que lo que quería era que me aguantaran. Que el odio se me acababa pronto y la costumbre no."

    "{i}Sobre la mesa de despacho espera el informe sobre la condesa exiliada, Romelia, y su propuesta desde el mar.{/i}"

    menu:
        "Qué hacer con la condesa exiliada:"

        "Firmar los nueve años":
            $ vn_tregua_romelia = "firmar"
            "{i}Aceptas la tregua de Romelia. El imperio respira once inviernos más. Elena sigue encerrada.{/i}"

        "Hundir el barco":
            $ vn_tregua_romelia = "hundir"
            "{i}Mandas la flota del sur. Romelia muere en el mar y las cartas dejan de llegar.{/i}"

        "No contestar":
            $ vn_tregua_romelia = "no_contestar"
            "{i}Guardas la carta en el cajón. Es la opción que elige el cuerpo de Eberardo y la única que no firma nada.{/i}"

    hide fg kazuki_en_vorgath with dissolve

    return "a6_e2_3"
