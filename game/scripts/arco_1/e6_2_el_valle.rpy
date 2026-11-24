## Arco 1 — Capítulo 6, Escena 6.2: El valle (ruta buena)

label a1_e6_2:
    $ vn_current_scene = "a1_e6_2"
    $ save_name = _("Arco 1 · El valle")
    scene bg a1_e6_2 with fade

    "{i}Noche. El cuerpo ha bajado por la escalera de mano, ha cruzado el tejado, ha saltado al corral, ha pasado el seto sin ruido. El bosque de Brumalbajo: robles, helechos, barro.{/i}"

    "{i}El cuerpo corre; yo voy dentro, contando los pasos. Atrás, la campana. Atrás, los perros. Atrás, la voz de Duran: «¡Padre! ¡Vuelva!». El cuerpo no vuelve. El cuerpo corre. La luna se esconde. El bosque huele a lluvia.{/i}"

    "{i}A la una, el cuerpo se detiene junto a un arroyo. La magia sale de las manos hacia el barro: una zancada falsa, una pista que se borra. La magia cobra: la mano se queda fría, la marca negra sube por la muñeca.{/i}"

    kn "Anoto: el bosque me cubre. Anoto: los perros se confunden. Anoto: el reflejo de Eberardo quiere volver; le doy un Padrenuestro, y el reflejo se calla."

    show fg eberardo at center with dissolve

    "{i}Al alba, el cuerpo sube una loma. Abajo, el valle de Brumalbajo, con el humo de Liria, con el campanario, con la casa de adobe y la higuera, blanca bajo la escarcha. El cuerpo mira atrás un minuto. El cuerpo no mira atrás un minuto más.{/i}"

    kn "El valle es verde y sucio, como todos los valles. Al final del valle, la Zona de Conflicto, donde los reinos nacen y mueren, donde los mercenarios cambian de amo como cambian de camisa."

    kn "Donde un hombre con una cara de cura y una marca negra en la muñeca puede comprar una identidad con monedas o con magia."

    kn "Un nuevo trámite. Un nuevo expediente. Anoto: el cuerpo aguanta. Anoto: el cuerpo tiene hambre; el cuerpo ha comido poco. Anoto: el cuerpo tiene sed; el arroyo está frío."

    kn "Anoto: el cuerpo tiene una voz en la garganta que no es la mía; le doy un Padrenuestro cada noche, y la voz se calla. Anoto: la voz no se va. Anoto: la voz se calla, pero no se va."

    hide fg eberardo with dissolve

    "{i}El cuerpo baja la loma, hacia el camino del sur. En la bolsa, la corona de papel rota, las sales, el rosario, el anillo. En el bolsillo, una moneda de Liria. En la muñeca, la marca negra. En la garganta, la voz. En la cara, la cara de Eberardo. En el alma, yo.{/i}"

    kn "Camino. La carretera del sur se abre, recta, con los álamos pelados, con el polvo. Detrás, el campanario de Liria se queda pequeño, después se queda gris, después se queda nada."

    kn "Delante, el valle, y después la Zona de Conflicto, y después el mundo. Un nuevo mundo, dicen. Un mundo nuevo es un trámite nuevo: se llena, se firma, se archiva."

    kn "Yo ya he archivado cinco. Archivo seis. El cuerpo camina. El cuerpo es mío. La cara es de otro. La voz es de otro. El alma es mía, y el alma es un expediente que no se cierra."

    $ vn_cuerpo = "eberardo"
    $ vn_voz = "kazuki"
    $ vn_aliada = "ninguna"
    $ vn_ruta = "oscura"
    $ vn_bruja = "viva"
    $ vn_humanos = "en_guerra"

    return "arco_2"
