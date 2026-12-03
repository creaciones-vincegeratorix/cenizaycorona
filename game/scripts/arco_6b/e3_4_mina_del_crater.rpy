################################################################################
## Escena 3.4 — La mina del cráter, amanecer

label a6b_e3_4:
    $ vn_current_scene = "a6b_e3_4"
    $ save_name = _("Arco 6b · La mina del cráter")
    scene bg a6b_e3_4 with fade

    "{i}La mina: una boca en la montaña, con vagonetas y raíles. Dentro, el aire huele a azufre y a algo dulce. Los esclavos trabajan con picos. Los capataces son demonios menores, con látigos de hueso.{/i}"

    "{i}Fuera, una pila de madera: no leña. Tablones para los ataúdes. Nadie los usa. Los muertos se apilan detrás de la pila, con la nieve negra encima.{/i}"

    "{i}La Coalición asalta la mina al alba. La lucha es corta: los demonios menores no son soldados, son capataces. Caen. Los esclavos no gritan de alegría: se quedan quietos, con los picos en la mano, mirando el cielo como si no lo creyeran.{/i}"

    show fg romelia at center with dissolve

    romelia "{i}(entrando, con el libro de cuentas){/i} ¿Cuántos?"

    borek "Doscientos doce vivos. Cuarenta y tres muertos. Los muertos llevan muertos una semana, más o menos."

    romelia "{i}(anotando){/i} Doscientos doce. Cuarenta y tres."

    "{i}Cierra el libro un momento.{/i}"

    romelia "¿Y los niños?"

    borek "{i}(bajando la voz){/i} Los que había. Doce. Están detrás, con las mujeres."

    "{i}Romelia va. Los doce niños están sentados en un rincón, con los ojos abiertos de par en par. No lloran. No hablan. Una niña, de unos seis años, tiene en la mano un trozo de pan duro. No lo come: lo acaricia.{/i}"

    romelia "{i}(arrodillándose, con la voz que no le sale){/i} Os vamos a llevar a un sitio seguro. Hay leche. Hay cama. Hay..."

    "{i}La niña la mira. Le tiende el pan.{/i}"

    romelia "{i}(cogiendo el pan, con las manos que tiemblan){/i} Sí. Sí. Gracias."

    "{i}Se levanta. Sale. En la entrada, se apoya en la pared y se queda quieta un rato. No llora. No puede. Lleva un año sin llorar y ya no sabe cómo se hace.{/i}"

    hide fg romelia with dissolve
    show fg ren at center with dissolve

    "{i}Ren entra con Kadee. Ve a los niños. Se arrodilla. Abre el reloj.{/i}"

    ren "{i}(bajo){/i} Puedo. Puedo quitarles... el miedo. El miedo es un recuerdo. Puedo rebobinarlo."

    kadee "No.{#llano}"

    ren "¿Por qué?"

    kadee "Porque si les quitas el miedo, les quitas lo único que les ha mantenido vivos. El miedo es suyo. No es tuyo."

    ren "{i}(cerrando el reloj){/i} Entonces no soy un héroe. Soy un reloj con patas."

    kadee "{i}(con una sonrisa pequeña){/i} Eres un niño con un reloj. Es peor. Y es mejor."

    "{i}Esa noche, muere uno de los viejos de la mina. No hay sangre: simplemente se queda quieto, con los dedos en el aire, a mitad de \"siete\". Dario se queda mirando, contando bajito. Aya le cierra los ojos al muerto, le coge la mano. No dice nada.{/i}"

    "{i}Al día siguiente, lo entierran detrás de la mina, con los otros cuarenta y tres. No hay ataúd. Hay una losa de madera con su nombre, que Aya escribe con un carbón.{/i}"

    "{i}Ren ayuda a cavar. La pala le corta las manos. No dice nada. Kadee le venda las manos.{/i}"

    kadee "Cada tumba es un segundo que no vas a poder rebobinar."

    ren "Lo sé."

    kadee "¿Y sigues cavando?"

    ren "¿Qué otra cosa puedo hacer?"

    kadee "Nada. Por eso sigues."

    "{i}Al final del día, desde la mina se ve el castillo de Rikarisu, arriba, en el borde del cráter. Las luces de la corte. Los estandartes de Vorgath. Ren lo mira. Abre el reloj. Lo cierra. No lo usa. Solo lo mira.{/i}"

    show fg ren at left with dissolve
    show fg romelia at right with dissolve

    menu:
        "{i}La puerta del cráter. El castillo espera arriba.{/i}"

        "Asaltar al alba":
            $ vn_ren_espero_viveres = False
            liora "{i}(sin dudar){/i} Al alba. No esperamos. Esperar es otra manera de cavar tumbas."
            "{i}Sin máquinas de asedio. La corte de Rikarisu ya está avisada.{/i}"
            ren "{i}(mirando el castillo){/i} Entonces al alba."
            romelia "{i}(anotando){/i} Al alba. Anotado."
            hide fg ren with dissolve
            hide fg romelia with dissolve
            return "a6b_e4_1"

        "Esperar a los víveres de Romelia":
            $ vn_ren_espero_viveres = True
            ren "{i}(mirando el castillo){/i} Esperaremos a los víveres. Sin suministros no llegaremos a la puerta."
            liora "{i}(con la voz baja){/i} Esperar es otra manera de cavar tumbas."
            romelia "{i}(anotando, sin levantar la vista){/i} Dos semanas. Anotado."
            "{i}Dos semanas junto a la boca de la montaña. Cuando los carros alcanzan por fin el campamento, en la mina han muerto otros sesenta. Solo entonces marchan hacia la corte.{/i}"
            hide fg ren with dissolve
            hide fg romelia with dissolve
            return "a6b_e4_1"
