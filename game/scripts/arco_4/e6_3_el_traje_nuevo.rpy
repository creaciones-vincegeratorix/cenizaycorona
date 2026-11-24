label a4_e6_3:
    $ vn_current_scene = "a4_e6_3"
    $ save_name = _("Arco 4 · El traje nuevo")
    scene bg a4_e6_3 with fade

    "{i}Cuando vuelve la luz, hay un cuerpo enorme de pie en medio del salón, con seis dedos en cada mano y la piel del color de las brasas apagadas, y ese cuerpo se mira las manos, y se las da la vuelta, y se toca la cara, y se ríe con una risa que suena a catedral.{/i}"

    show fg kazuki_en_vorgath at left with dissolve

    "{i}Con la voz nueva, bajo la cabeza para mirar a Sera, que está en el suelo.{/i}"

    kv "Anoto: el traje nuevo me queda grande. Anoto: el traje nuevo me queda bien. Anoto: ya no hay voz de Eberardo. Anoto: se fue gritando. Anoto: se fue como tenía que irse."

    show fg sera_demonio at right with dissolve

    "{i}Sera se levanta. Se limpia la boca con el dorso de la mano. Se miran.{/i}"

    "{i}Su voz suena plana, de todos los días.{/i}"

    sera "Hola."

    "{i}Respondo con la voz de catedral.{/i}"

    kv "Hola."

    sera "¿Te duele?"

    kv "Me duele todo. Me duele hasta el nombre."

    sera "Bien. Que te duela. Así sé que es verdad."

    $ vn_cuerpo = "vorgath"
    $ vn_voz = "kazuki"
    $ vn_aliada = "sera_demonio"
    $ vn_ruta = "oscura"

    hide fg sera_demonio with dissolve
    hide fg kazuki_en_vorgath with dissolve

    return "a4_e7_1"
