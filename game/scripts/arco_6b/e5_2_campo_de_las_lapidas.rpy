################################################################################
## Escena 5.2 — El campo de las lápidas, la frontera, al atardecer

label a6b_e5_2:
    $ vn_current_scene = "a6b_e5_2"
    $ save_name = _("Arco 6b · El campo de las lápidas")
    scene bg a6b_e5_2 with fade

    "{i}Un campo de madera: cientos de losas, unas con nombre, otras sin él. La de Kadee. La de Veyra. La de Sera, sin nombre.{/i}"

    "{i}La de los cuarenta y tres de la mina, con nombres que Romelia anotó. La de Dario, que murió al invierno, sin hablar, con la mano en la de Aya.{/i}"

    show fg ren at center with dissolve

    "{i}Liora está de pie, con una lista en la mano. Lleva la capa de su hermano; el hombro le duele con el frío. Ren está a su lado, con las manos vendadas, el pelo blanco en las sienes, el reloj apagado en el bolsillo.{/i}"

    liora "{i}(leyendo la lista){/i} Kadee, rango A, Ashwick. Veyra, sabia de Milis. La espada del monstruo, sin nombre. Dario, de Tarem. Nilo, de Tarem, nueve años."

    liora "Los cuarenta y tres de la mina. Los trescientos del desfiladero. Los ciento cuarenta de la puerta del cráter. Los que no caben en la lista."

    ren "{i}(con la voz pequeña){/i} ¿Cuántos son en total?"

    liora "No lo sé. La Condesa dice que catorce mil. Dice que es una manera de decir que no caben en el libro. Los números redondos son mentira."

    ren "{i}(mirando la losa de Sera){/i} ¿Por qué no le pusimos un nombre?"

    liora "Porque no lo sabíamos. Porque nadie lo sabía. Porque ella no lo dijo. Porque quizá no lo tenía."

    ren "Todos tenemos uno."

    liora "No todos lo usamos."

    "{i}Se quedan. El sol baja. Las losas proyectan sombras largas, todas hacia el mismo lado, como si las arrastrara una mano.{/i}"

    ren "{i}(bajo){/i} ¿Valió la pena?"

    liora "{i}(sin mirarlo, con la voz plana){/i} No me hagas esa pregunta. La gente sigue viva. Eso no es un consuelo: es un hecho. Los hechos no valen la pena. Solo valen."

    ren "{i}(con una risa que no es risa){/i} Esa es la respuesta más rara que me han dado."

    liora "No es una respuesta. Es un trámite."

    "{i}Saca una rama de fresno, la clava en la tierra, junto a la losa de Sera. No dice nada más. No hace falta.{/i}"

    hide fg ren with dissolve

    return
