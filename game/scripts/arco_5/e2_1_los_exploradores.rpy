################################################################################
## Escena 2.1 — Los exploradores

label a5_e2_1:
    $ vn_current_scene = "a5_e2_1"
    $ save_name = _("Arco 5 · Los exploradores")
    scene bg a5_e2_1 with fade

    "{i}Viento seco, olor a polvo y a estiércol. Un camino de herradura que baja de la Cordillera del Dragón Rojo.{/i}"

    "{i}Los exploradores son tres: un kobold con un cuerno de señal, un orco con una ballesta de madera y una Migurd con los ojos cerrados, que lee el rastro del aire.{/i}"

    "{i}La aldea de Torrava está en un recodo del valle de Brumalbajo, a dos días de la Zona de Conflicto, bajo la bandera de Valdoria y el obispado de Asura.{/i}"

    "{i}Cuatrocientas almas, un molino, una iglesia de piedra, un pozo, un mercado de dos puestos. Una placa de bronce junto al pozo: \"El agua es de Dios\".{/i}"

    show fg kazuki_en_vorgath at center with dissolve

    "{i}La exploradora Migurd habla con los ojos cerrados.{/i}"

    "Explorador Migurd" "Humo de leña. Trigo en eras. Una campana que pesa cuatro arrobas. No hay guarnición. Hay un capellán, un herrero cojo y un perro que no para de ladrar. El perro es lo más peligroso."

    kv "¿El capellán?"

    "Explorador Migurd" "Un hombre solo. Cura, bautiza, entierra. El de la aldea de Liria era igual. Usted mató al de Liria, ¿no?"

    kv "No maté a nadie. El cuerpo de Eberardo lo hizo. Yo llegué después. No es una excusa. Es un parte de guerra."

    "{i}Silencio. El orco mira al kobold. El kobold hace sonar su cuerno una sola vez, sin aire, un ruido de tos.{/i}"

    "Explorador Orco" "Mi señor, si la tomamos, ¿qué hacemos con los niños? Los niños no trabajan y comen. El último pueblo, el que tomó Gorza, los tiramos al pozo. Gorza dice que es prudente."

    kv "Gorza no vuelve a tocar un pozo. Eso también es una orden. Que suba un mensajero a Rikarisu. Zarn necesita la cifra de bocas antes de que oscurezca."

    kv "Y que alguien le quite la ballesta al orco de la vanguardia; no quiero una matanza antes de la decisión."

    "Explorador Orco" "¿Por qué?"

    kv "Porque una aldea no es una cifra. Es una cifra que sangra. La diferencia importa en el libro."

    hide fg kazuki_en_vorgath with dissolve
    return "a5_e2_2"
