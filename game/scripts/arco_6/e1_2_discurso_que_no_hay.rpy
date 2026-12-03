################################################################################
## Escena 1.2 — El discurso que no hay

label a6_e1_2:
    $ vn_current_scene = "a6_e1_2"
    $ save_name = _("Arco 6 · El discurso que no hay")
    scene bg a6_e1_2 with fade

    "{i}Se supone que hay un discurso. Kazuki lo ha pensado durante semanas, en la cabeza, con frases de su vida pasada y frases de la iglesia de Liria mezcladas.{/i}"

    show fg kazuki_en_vorgath at center with dissolve

    "{i}Se levanta, mira la sala, abre la boca y decide que no.{/i}"

    kv "{i}(en voz alta){/i} Está bien. Vamos a comer."

    "{i}La corte no sabe qué hacer un segundo. Luego aplaude.{/i}"

    "{i}El aplauso dura más de lo que debería, porque la gente que aplaude demasiado tiempo empieza a tener miedo de dejar de aplaudir y ese miedo es el pegamento de este imperio.{/i}"

    kn "Bonito. Un aplauso que no se atreve a parar. Es lo más cerca que he estado de una oración en años."

    $ vn_cuerpo = "vorgath"
    $ vn_voz = "kazuki"
    $ vn_aliada = "sera_demonio"
    $ vn_ruta = "oscura"
    $ vn_humanos = "esclavizados"

    hide fg kazuki_en_vorgath with dissolve

    return
