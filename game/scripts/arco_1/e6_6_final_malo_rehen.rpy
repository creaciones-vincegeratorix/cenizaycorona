## Arco 1 — Capítulo 6, Escena 6.6: Final malo: El rehén (ruta de captura)

label a1_e6_6:
    $ vn_current_scene = "a1_e6_6"
    $ save_name = _("Arco 1 · Final malo: El rehén")
    $ vn_rehen_elena = True
    scene bg a1_e6_6 with fade

    show fg elena at right with dissolve
    show fg mara at left with dissolve

    "{i}El cuerpo coge a Elena por la cintura, con el cuchillo de cocina en la otra mano, y la sube al caballo. Mara está en la puerta, con las manos vacías. La aldea se para. Nadie toca al cura. Nadie toca a la niña.{/i}"

    ke "Nadie se mueva. Nadie toque el caballo. La niña viene conmigo. Cuando esté en el valle, la suelto."

    elena "...No me sueltes. No me sueltes nunca."

    hide fg mara with dissolve

    kn "El cuerpo espolea. El caballo corre por la calle, y la aldea se abre, y la verja se cierra detrás. El bosque. El valle. El camino. Elena va delante, rígida, con la espalda recta."

    kn "Elena no llora. Elena mira al frente y dice, sin volverse: «Mi padre te esperaba en la puerta. Tú llegaste tarde.» El cuerpo no responde. El cuerpo no tiene respuestas. El cuerpo solo tiene el caballo, el cuchillo y el viejo expediente."

    "{i}A mediodía, el caballo se cansa. El cuerpo lo nota. El cuerpo se detiene junto a un arroyo. Elena se baja sola, sin que nadie la baje. Elena se aleja dos pasos, se arrodilla y bebe.{/i}"

    "{i}El cuerpo la mira. El cuerpo calcula: una niña, un caballo, un bosque, una persecución. El cuerpo calcula mal, porque el cuerpo no calcula, calcula el viejo expediente, y el viejo expediente siempre calcula mal cuando hay una niña que mira al frente y dice «tarde».{/i}"

    show fg duran at left with dissolve

    "{i}La persecución llega al atardecer. No son los hombres de Duran los primeros; son los vecinos, con horcas, con perros, con una prisa de aldea. Duran va detrás, a caballo, solo, con la lanza baja y la cara de un hombre que ha perdido algo que no sabe nombrar.{/i}"

    "{i}El cuerpo deja el cuchillo en el suelo. El cuerpo levanta las manos. Elena se levanta, sola, y camina hacia Duran, y no mira atrás. Elena no mira atrás en toda su vida.{/i}"

    hide fg elena with dissolve
    hide fg duran with dissolve
    scene black with fade

    "{i}La celda. El juicio. La sentencia: la hoguera. Duran no obedece: Duran renuncia. Otro hombre, de la capital, manda. El cuerpo se deja quemar. El cuerpo no dice nada. El cuerpo solo reza, en la voz de Eberardo, y el fuego se come la oración.{/i}"

    kn "Anoto: el rehén era la niña. Anoto: el rehén era el cuerpo. Anoto: el rehén era la casa. Anoto: el rehén era yo."

    return "final_malo_1"
