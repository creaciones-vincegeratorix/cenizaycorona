## Arco 6c — Capítulo 2 — Escena 2.3: La tienda del Señor

label a6c_e2_3:

    $ vn_current_scene = "a6c_e2_3"
    $ save_name = _("Arco 6c · La tienda del Señor")
    scene bg a6c_e2_3 with fade

    "{i}La tienda de Kazuki es un edificio de campaña con una mesa, un mapa, una lámpara de aceite y una pila de papeles que sube hasta la rodilla. Huele a tinta y a sebo.{/i}"

    "{i}Kazuki está sentado, escribiendo. Escribe con la mano izquierda, porque la derecha, la de la espada, está ocupada en sostener un abrecartas. No levanta la vista cuando entra Sera.{/i}"

    show fg kazuki_en_vorgath at left with dissolve
    show fg sera_demonio at right with dissolve

    kv "Ya huele a almendras. La almendra es el olor de la traición en las novelas. En la vida no huele a nada. La vida huele a sebo y a tinta."

    kv "Nota: ella ha entrado sin llamar. Nota: los guardias no la han parado. Nota: los guardias la dejan pasar porque es la señora. Nota: la señora es la que mata."

    sera "Estoy de pie."

    kv "Ya lo veo."

    sera "¿No vas a llamar a los guardias?"

    kv "¿Para qué? Si te dejaran pasar, es que ya está decidido. Nota: la burocracia del poder es así: los guardias obedecen al que decide. El que decide eres tú."

    sera "No he decidido nada."

    kv "Mentira. Tú decides antes de entrar. Lo que haces después es ejecutar. La ejecución es lo de menos."

    if vn_sera_arma == "espada":
        "{i}La espada del Grifo quedó apoyada fuera, en la entrada de la cocina. Sera se queda de pie, con el hombro vacío y el cuchillo en la manga.{/i}"
    else:
        "{i}Sera se queda de pie, con el cuchillo en la manga.{/i}"

    "{i}Kazuki sigue escribiendo. La lámpara hace un ruido de gota. Fuera, un caballo relincha. La escena es pequeña, y por eso duele: no hay nada épico, solo una tienda, una lámpara, dos personas que se han mirado sin asco.{/i}"

    sera "¿En qué estás?"

    kv "En la paz. En el tratado. En las cláusulas. Nota: frontera en la Cordillera. Nota: prisioneros. Nota: esclavos."

    kv "Nota: los muertos no se devuelven. Nota: los muertos nunca se devuelven. Eso lo he puesto en la cláusula séptima. Es la única cláusula que no se negocia."

    sera "¿Y quién firma?"

    kv "Yo. Hasta que me muera. Y después, tú."

    sera "¿Yo?"

    kv "Tú. La señora. La que queda cuando el señor se acaba. Eso es lo que he aprendido en este mundo: el señor se acaba, y la señora se queda con el trámite."

    kv "Nota: tú vas a firmar. Nota: yo te lo estoy diciendo antes de que lo decidas tú."

    "{i}Silencio. La gota de la lámpara. Sera saca el cuchillo de la manga. No brilla: el aceite de cocina lo tiene apagado.{/i}"

    sera "¿Y si no quiero firmar?"

    kv "Firmas. Firmas porque no hay nada más. Firmas porque el mundo es un trámite y tú eres la única que queda para el siguiente."

    kv "Nota: lo sé porque yo era así. Nota: yo era oficinista. Nota: el oficinista firma. Nota: el oficinista no se jubila."

    sera "No eres un oficinista. Eres un monstruo."

    kv "Es lo mismo. Solo cambia la longitud del nombre."

    "{i}Sera se acerca. Tres pasos. El cuchillo está en su mano, con la punta baja, como un lápiz.{/i}"

    "{i}Kazuki no se levanta. No se pone de pie. No se defiende. Se queda sentado, con la pluma en la mano, y la última cosa que hace es terminar una línea: «Cláusula séptima: los muertos no se devuelven.»{/i}"

    if vn_conto_cinco_vorgath:
        sera "Le contaste lo de las cinco y a mí no."
        "{i}Kazuki no niega. La pluma apenas tiembla sobre el punto final.{/i}"

    sera "¿Por qué no te defiendes?"

    kv "Porque no hay nada que defender. Nota: el cuerpo no es mío. Nota: el alma no es mía. Nota: el trámite sí. Y el trámite ya está en la mesa."

    "{i}El cuchillo entra. No hace ruido: es un cuchillo de cocina, y los cuchillos de cocina no hacen ruido cuando entran en la carne. Hacen el ruido de una bolsa de papel mojado.{/i}"

    "{i}Kazuki se queda quieto. La pluma cae. La lámpara se apaga sola, o se apaga por la corriente, o se apaga porque alguien la apaga. No se sabe.{/i}"

    scene black with fade

    "{i}Corte a negro. Un segundo. Después, el sonido de un cuerpo grande que cae: no un golpe, sino el desplome lento de un árbol viejo que por fin se rinde.{/i}"

    "{i}El trono de campaña se tira. Los papeles vuelan. La tienda entera huele a sebo, a tinta y a almendra.{/i}"

    return
