################################################################################
## Escena 3.3 — La carta del barco

label a6_e3_3:
    $ vn_current_scene = "a6_e3_3"
    $ save_name = _("Arco 6 · La carta del barco")
    scene bg a6_e3_3 with fade

    "{i}La Condesa Romelia, exiliada, escribe una carta que le llega igual porque las cartas llegan: son el único sistema que la censura no domina del todo.{/i}"

    show fg kazuki_en_vorgath at left with dissolve
    show fg romelia at right with dissolve

    romelia "{i}(voz de la carta){/i} Señor: le escribo porque no me queda otro oficio. Le ofrezco tres puertos y una tregua de nueve años."

    romelia "No le ofrezco nada moral: usted ya no negocia con moral y yo tampoco. Firmo por la logística."

    romelia "La logística dice que usted no puede sostener el norte más de once inviernos y usted lo sabe y por eso le mando esta carta el año décimo."

    hide fg romelia with dissolve

    kn "Once inviernos. Me ha hecho la cuenta. Me ha hecho la cuenta como yo hacía las de la compra."

    if vn_tregua_romelia == "firmar":
        "{i}La firma ya está puesta en la tregua de nueve años, pero igual guarda la carta en un cajón y la saca cada tanto, para recordar el sabor exacto de aquella cuenta.{/i}"
    elif vn_tregua_romelia == "hundir":
        "{i}La flota del sur ya salió hacia su barco y no volverán a llegar más sobres; aun así, guarda la carta en un cajón y la saca cada tanto.{/i}"
    else:
        "{i}No contesta. Guarda la carta en un cajón y la saca cada tanto, que es una forma de contestar sin firmar nada.{/i}"

    $ vn_cuerpo = "vorgath"
    $ vn_voz = "kazuki"
    $ vn_aliada = "sera_demonio"
    $ vn_ruta = "oscura"
    $ vn_humanos = "esclavizados"

    hide fg kazuki_en_vorgath with dissolve

    return
