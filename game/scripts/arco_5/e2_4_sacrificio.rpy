################################################################################
## Escena 2.4 — Las consecuencias: sacrificio

label a5_e2_4:
    $ vn_current_scene = "a5_e2_4"
    $ save_name = _("Arco 5 · Torrava: sacrificio")
    scene bg a5_e2_4 with fade

    "{i}La noche. Un círculo de piedras en la era, traído por los demonios. Fuego verde. La lista la escribe Urag con una pluma de cuervo. No nombres: números. Cuarenta y uno. No se dice por qué cuarenta y uno.{/i}"

    "{i}El ritual es un trámite de poder: corazón y sangre, el arte del Devorar que Vorgath conocía y que yo, en esta cara, no necesito pero respeto.{/i}"

    show fg kazuki_en_vorgath at center with dissolve

    "{i}Urag lee la lista, sin emoción.{/i}"

    urag "Los elegidos: los sanos de dieciocho a cuarenta años, doce. Los débiles: ocho. Los que se ofrecieron: veintiuno. Los que se ofrecieron son los que tienen hijos. Es curioso. O es lógico. No sé."

    kv "Que no se sepa quién se ofreció. Que todos crean que fue el azar. El azar es más barato que la justicia."

    scene black with fade

    "{i}El rito se hace fuera de campo, tras el círculo de piedras. No lo describo. No hace falta.{/i}"

    scene bg a5_e2_4 with fade

    "{i}Al alba, el humo es negro y huele a hierro, y la campana de la iglesia no suena, y el padre Anselmo está arrodillado en la plaza con el libro abierto en el suelo, y no hay lágrimas, hay un temblor seco, como el de una máquina que se ha quedado sin aceite.{/i}"

    "{i}Los supervivientes reciben la marca: un punto de fuego frío en la muñeca. Los demonios los llaman \"los señalados\".{/i}"

    "{i}Los aldeanos se lo dirán a los refugiados, y los refugiados se lo dirán a Ashwick, y Ashwick se lo dirá a la Iglesia, y la Iglesia lo convertirá en una cruzada. Un sacerdote lee el humo y escribe: \"la noche de los inocentes\". No eran inocentes. Eran una cuota.{/i}"

    show fg kazuki_en_vorgath at left with dissolve
    show fg sera_demonio at right with dissolve

    "{i}Después, con la espada sin envainar, Sera mira el círculo.{/i}"

    sera "Yo he matado. Usted lo sabe. Pero esto no es matar. Esto es {i}administrar{/i}."

    kv "Sí."

    sera "¿Y duerme?"

    kv "Duermo. Eso es lo que no perdona."

    hide fg sera_demonio with dissolve
    hide fg kazuki_en_vorgath with dissolve
    return "a5_e3_1"
