label a7_e5_3:
    $ vn_current_scene = "a7_e5_3"
    $ save_name = _("Final Malo 5 · Patio de la fortaleza")
    scene bg a7_e5_3 with fade

    "{i}Lo ejecutan al amanecer, entre soldados que están cansados y que miran el reloj. No hay multitud. Nadie aplaude.{/i}"

    "{i}La guerra ya ganada es aburrida y la aburrición es el peor de los castigos para un hombre que quiso ser el centro del mundo.{/i}"

    show fg kazuki_en_vorgath at center with dissolve

    kn "Quise ser el centro del mundo y ahora soy un trámite más de una mañana de martes en una fortaleza que ni sé cómo se llama."

    hide fg kazuki_en_vorgath with dissolve
    scene black with fade

    "{i}El cielo de Brumalbajo es el mismo de siempre.{/i}"

    scene bg a7_e5_3 with fade
    show fg romelia at center with dissolve

    "{i}La Condesa Romelia, desde una ventana, ve el final sin interés y vuelve a sus cuentas. Hay que reconstruir tres aldeas, dos puentes y una iglesia.{/i}"

    "{i}Anota: iglesia. Luego tacha: iglesia. Luego vuelve a escribir: iglesia.{/i}"

    hide fg romelia with dissolve

    $ vn_cuerpo = "muerto"
    $ vn_voz = "kazuki"
    $ vn_bruja = "viva"
    $ vn_humanos = "en_guerra"
    $ vn_final_alcanzado = _("Final Malo 5 — La Coalición pasa la factura")

    return "fin_historia"
