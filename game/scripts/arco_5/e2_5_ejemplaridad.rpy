################################################################################
## Escena 2.5 — Las consecuencias: ejemplaridad cruel

label a5_e2_5:
    $ vn_current_scene = "a5_e2_5"
    $ save_name = _("Arco 5 · Torrava: ejemplaridad")
    scene bg a5_e2_5 with fade

    "{i}La plaza, al mediodía, con la luz blanca y sin piedad. Seis horcas de madera de roble, construidas en una noche por los orcos.{/i}"

    "{i}Seis notables: la alcaldesa, el herrero, el capitán de la guardia, el recaudador, el monaguillo mayor y el padre Anselmo. Los seis son adultos. Los niños están detrás, junto a las madres. Se les deja mirar. Esa es la crueldad: que miren.{/i}"

    show fg kazuki_en_vorgath at center with dissolve

    kv "Que se entere el valle. Que se entere Asura. Que se entere el obispo. Que se entere la Iglesia. Que se entere el héroe que aún no ha nacido. Esta aldea no existe. Es un aviso."

    scene black with fade

    "{i}Los detalles se quedan fuera de campo, tras las horcas; lo que queda es el sonido: un golpe de madera, un clic de la trampa, y un silencio que dura más que el grito.{/i}"

    scene bg a5_e2_5 with fade

    "{i}Después, la aldea no es una aldea: es un hueso. Los que quedan trabajan sin hablar. Las cosechas entran al cráter con una puntualidad de reloj.{/i}"

    "{i}El valle de Brumalbajo, que antes era de Valdoria, ahora es de nadie: los campesinos de las otras aldeas han huido a la Zona de Conflicto, y la Zona los ha tragado.{/i}"

    "{i}La Coalición gana un mártir por cada horca. El general Varga, cuando recibe el parte, anota al margen: \"horcas: seis. utilidad: nula. coste: incalculable\". Romelia, que aún no tiene el mando, anota en su libro: \"las horcas son gratis. los mártires, caros\".{/i}"

    show fg kazuki_en_vorgath at center with dissolve

    kv "Elegí la forma. No la aldea. La aldea era una cifra que sangra, y la forma es el membrete."

    kv "En el libro de Zarn, Torrava es una línea: \"cuota anual, ocho mil fanegas\". En el libro de Sera, es una niña que me miraba. En el mío, es una línea y una niña."

    kv "No hay diferencia. La hay. La hay y no me quita el sueño, que es lo que me quita el sueño."

    hide fg kazuki_en_vorgath with dissolve
    return "a5_e3_1"
