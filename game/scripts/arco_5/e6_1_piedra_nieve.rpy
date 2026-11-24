################################################################################
## Escena 6.1 — La fortaleza de Piedra Nieve, otoño

label a5_e6_1:
    $ vn_current_scene = "a5_e6_1"
    $ save_name = _("Arco 5 · Piedra Nieve")
    scene bg a5_e6_1 with fade

    "{i}Para romper el cerco del invierno hay que tomar la fortaleza que cierra el paso del norte. Es una fortaleza fea, cuadrada, sin grandeza, construida para aguantar y no para impresionar. Aguanta catorce semanas.{/i}"

    "{i}Catorce semanas de asedio. Catorce semanas de hambre, que es un trámite largo y aburrido y que se narra por las cosas pequeñas.{/i}"

    "{i}Se narra por una gata que se come el cordel de una tienda, por un soldado que se aprende de memoria un poema que le enseñó su abuela y que lo repite en voz alta hasta que se le olvida la mitad, por una carta que no se manda.{/i}"

    show fg kazuki_en_vorgath at left with dissolve
    show fg sera_demonio at right with dissolve

    "{i}En la tienda del estado mayor, Sera tiene las ojeras hasta el suelo.{/i}"

    sera "Mañana entran los asaltos."

    kv "¿Tú qué harías?"

    sera "Esperaría. Un mes más y se comen las botas."

    kn "Ella diría esperar. Ella siempre diría esperar porque esperar es lo que ella mejor hace del mundo y porque esperar es lo único que no duele. Y sin embargo. Y sin embargo."

    hide fg sera_demonio with dissolve
    hide fg kazuki_en_vorgath with dissolve
    return "a5_e6_2"
