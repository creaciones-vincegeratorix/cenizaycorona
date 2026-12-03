################################################################################
## Escena 4.1 — El cuerpo que no envejece

label a6_e4_1:
    $ vn_current_scene = "a6_e4_1"
    $ save_name = _("Arco 6 · El cuerpo que no envejece")
    scene bg a6_e4_1 with fade

    "{i}Vorgath tenía quinientos años y ninguno se le notaba. Ahora le toca a Kazuki descubrir lo que quinientos años significan en un cuerpo que no se cae.{/i}"

    show fg kazuki_en_vorgath at left with dissolve
    show fg sera_demonio at right with dissolve

    kn "El pelo de Sera se pone blanco. Las manos de Sera se ponen finas. Los ojos de Sera se ponen cansados y yo sigo igual, con esta cara enorme, con estas cuernas, con esta voz que suena a cueva."

    kn "Uno cree que la inmortalidad es un premio y resulta que la inmortalidad es un espejo que te obliga a mirar cómo se te cae el mundo al lado."

    "{i}Sera envejece. Sera envejece y Kazuki no, y esa es la única crueldad del imperio que no escribió él y que no puede firmar ni anular.{/i}"

    sera "{i}(en la cama, un invierno, con la voz de los resfriados){/i} No me mires con esa cara."

    kv "¿Con qué cara?"

    sera "Con la cara de lástima. Con lástima no. Con lástima ya tuve suficiente."

    "{i}Él calla. El cuerpo de Vorgath calla bien: es un cuerpo hecho para presidir, no para consolar.{/i}"

    sera "{i}(pasado un rato){/i} ¿Sabes lo que me gusta de ti?"

    kv "No.{#llano}"

    sera "Que nunca me tuviste lástima. Que me miraste como se mira a una cosa. Y yo estaba tan cansada de que me mirasen como a una persona."

    hide fg sera_demonio with dissolve
    hide fg kazuki_en_vorgath with dissolve

    return
