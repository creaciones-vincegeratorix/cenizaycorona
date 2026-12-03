################################################################################
## Escena 3.2 — Tarem, la aldea vacía, mediodía

label a6b_e3_2:
    $ vn_current_scene = "a6b_e3_2"
    $ save_name = _("Arco 6b · Tarem, la aldea vacía")
    scene bg a6b_e3_2 with fade

    if not vn_ren_libero_aldeas:
        "{i}La columna avanza sin detenerse en la frontera. Cuando pisan al fin el primer pueblo del camino hacia el cráter, ya no hay nadie a quien librar.{/i}"

    "{i}La aldea de Aya. Las casas de madera y piedra, las puertas abiertas. Los campos quemados: no ceniza gris, ceniza blanca, que huele a caramelo.{/i}"

    "{i}El pozo, lleno de agua negra. La campana de la iglesia, derretida en el campanario, con la forma de una lágrima.{/i}"

    aya "{i}(entrando, con la cesta de cocina en la mano){/i} Aquí. Aquí está mi casa. Aquí está mi puerta. Aquí está el clavo donde colgaba la capa de Dario."

    aya "Aquí está el banco donde Nilo se comía las manzanas. Aquí está. Aquí está. Aquí está."

    "{i}Entra en la casa. La cama está hecha. En la mesa, un plato con una manzana podrida. En el suelo, un caballo de madera, el juguete de Nilo.{/i}"

    "{i}Lo coge. No llora. No puede. Lleva dos meses sin llorar y ya no sabe cómo se hace.{/i}"

    aya "{i}(bajo){/i} Dario. Nilo. Dario. Nilo."

    "{i}Fuera, los soldados registran las casas. Encuentran el pozo: dentro, treinta y dos pares de zapatos, adultos y niños, ordenados, limpios, como si alguien los hubiera lavado. Nadie los toca. Nadie los nombra.{/i}"

    borek "{i}(el capitán honrado y lento, con la barba gris){/i} Señora. No entre al pozo."

    aya "¿Por qué? ¿Qué hay?"

    borek "Lo que hay es mejor no verlo. Lo que hay es para contarlo después, y yo no quiero contarlo."

    aya "{i}(con la voz plana){/i} Déjeme pasar. Soy de aquí. Si hay algo de mi familia, quiero saberlo."

    "{i}Borek la deja pasar. Aya mira. Los zapatos. No hay más. No hay cuerpo. Solo los zapatos, ordenados. Alguien los lavó. Alguien los alineó. Eso es lo que la rompe: el orden. El orden es peor que la sangre.{/i}"

    aya "{i}(saliendo, con el caballo de madera){/i} No. No. No."

    "{i}Se sienta en el banco de la puerta. Se queda. Los soldados le dejan un plato de sopa. No lo come. Se queda.{/i}"

    "{i}Por la tarde, llega una columna: los esclavos de Tarem, liberados de un convoy demoníaco. Vienen andando, despacio, con la mirada de quien no sabe que ha llegado. Van descalzos. Van en silencio.{/i}"

    "{i}Entre ellos, Dario: treinta y ocho años, el pelo canoso, los huesos de la cara como cuchillos. No habla. Cuenta, bajito, con los dedos: uno, dos, tres, cuatro...{/i}"

    aya "{i}(corriendo hacia él){/i} Dario. Dario. Soy yo. Soy yo."

    dario "{i}(sin mirarla, contando){/i} cinco, seis, siete, ocho..."

    aya "Dario, soy yo. Estoy aquí. Nilo no está. Nilo no está. Dario, mírame."

    dario "{i}(al fin, levantando la vista, con los ojos vacíos){/i} Nilo. Nilo. Nilo."

    "{i}Señala el pozo. Aya lo abraza. Dario no abraza: se queda rígido, contando con los dedos, contra su hombro. Uno, dos, tres, cuatro...{/i}"

    show fg ren at center with dissolve

    "{i}Ren llega con los sanadores. Ve a Aya, ve a Dario. Se arrodilla.{/i}"

    ren "{i}(a los sanadores){/i} Haced algo. Por favor. Haced algo."

    "Sanadora" "No hay heridas. No hay nada que curar."

    ren "Entonces... yo. Yo puedo."

    "{i}Saca el reloj. Lo abre. Mira a Dario. Gira la corona.{/i}"

    "{i}El tiempo se detiene. El aire se espesa. Ren toca la frente de Dario. Intenta rebobinar: no hay herida que rebobinar; hay un agujero que no está en el cuerpo, está en el recuerdo.{/i}"

    "{i}El hombre perdió el recuerdo de su hijo y el recuerdo de cómo volver a encontrarlo. Ren intenta, intenta, intenta. La nariz le sangra. Le baja por la barbilla, sobre el uniforme blanco. El tiempo vuelve. Dario sigue contando.{/i}"

    dario "...cinco, seis, siete..."

    ren "{i}(llorando, con la sangre en la boca){/i} No puedo. No puedo. No puedo."

    "{i}Kadee se arrodilla junto a él. Le coge la muñeca, donde está la marca del reloj. Se la aprieta.{/i}"

    kadee "Basta. Basta. No puedes arreglar un agujero que no es del cuerpo."

    ren "¿Entonces qué hago?"

    kadee "Lo que hago yo. Quedarte. Quedarte hasta que se haga de noche."

    hide fg ren with dissolve

    "{i}Se quedan. Aya abraza a Dario. Ren se sienta en el suelo, con la sangre secándose en la barbilla. El caballo de madera sigue en la puerta. Nadie lo recoge.{/i}"

    return
