label a4_e1_2:
    $ vn_current_scene = "a4_e1_2"
    $ save_name = _("Arco 4 · El campamento Arralla")
    scene bg a4_e1_2 with fade

    "{i}Una hondonada entre colinas de basalto. Tipis de piel curtida con maná cosido en las costuras: la piel brilla, parpadea, se encoge con el viento. Hay huesos apilados en pirámides pequeñas, no como trofeos, sino como leña.{/i}"

    "{i}Los demonios de la tribu son medianos, grises, de ojos amarillos y cuernos que les crecen torcidos, cada uno distinto, como si el cuerno fuera una opinión. Nos miran pasar. No nos atacan. Todavía.{/i}"

    show fg eberardo_poseido at left with dissolve
    show fg sera at right with dissolve

    "{i}Un anciano demonio, con la piel agrietada como barro seco, nos habla sentado junto al fuego, sin levantarse.{/i}"

    gorr "Forasteros. ¿Traéis fuego o traéis hambre?"

    ke "Traemos hambre. El fuego ya lo llevamos dentro."

    "{i}Gorr sonríe, y al sonreír se le ven los dientes negros.{/i}"

    gorr "Eso dice el que viene a devorar. Aquí devorar es un oficio, no un deporte. ¿Sabéis la regla del campamento?"

    "{i}Sera responde en voz baja, evasiva, con la mano cerca de la empuñadura.{/i}"

    sera "Que el fuerte manda."

    gorr "Que el fuerte manda {i}hasta que otro más fuerte llega y lo manda a él{/i}. ¿Veis esa pila?"

    "{i}Señala los huesos apilados junto al fuego.{/i}"

    gorr "Es de mi hijo. Llegó hace tres lunas, más fuerte que yo, y me mandó. Yo le dejé mandar. Luego llegó otro, más fuerte que él, y le mandó a él. Luego yo volví."

    gorr "Así, durante cuatrocientos años. No hay rey. Hay una fila. La fila avanza cuando alguien empuja."

    ke "Una fila que no avanza. Como la de la oficina de subsidios."

    gorr "¿Qué es una oficina?"

    ke "Un lugar donde la gente hace cola para que le digan que no."

    "{i}Gorr se ríe, una risa de piedras.{/i}"

    gorr "Entonces es sagrado. Aquí también. La cola es lo único sagrado. El que se salta la cola, la cola se lo traga."

    "{i}Un demonio joven, más alto que Gorr, se levanta de la otra punta del fuego. Se llama Vek, lo sé por el hilo de maná que le sale del pecho: un hilo gordo, verde, que tiembla. Se acerca a Sera. Le clava los ojos.{/i}"

    vek "La hembra huele a humana. Huele a jabón de milisiano. Huele a {i}carne de prestado{/i}."

    "{i}Sera no se mueve; su voz sale plana.{/i}"

    sera "Sí."

    vek "¿Y el macho? ¿También huele a prestado?"

    "{i}Los Ojos Demoníacos me arden; el hilo de Vek sube de intensidad.{/i}"

    ke "Prestado. Todo el mundo aquí es prestado. Tu cuerno es prestado de tus padres. Tu fuerza es prestada del maná. La única pregunta es a quién se la vas a devolver."

    "{i}Silencio. Vek no entiende la metáfora. A los demonios no les gustan las metáforas; las metáforas son una manera de esconder la carne, y la carne es lo único honesto. Pero Gorr se vuelve a reír.{/i}"

    gorr "Este habla como un demonio viejo. Los viejos hablamos con rodeos porque ya no tenemos prisa. Vek, siéntate. El de los rodeos quiere algo. Los que quieren algo siempre hablan con rodeos."

    ke "Quiero un lugar en la fila."

    gorr "La fila no se pide. Se empuja."

    menu:
        "{i}Cómo entrar en la tribu.{/i}"

        "Retar a Vek en duelo.":
            ke "Entonces empujo. Que se levante Vek."
            hide fg sera with dissolve
            hide fg eberardo_poseido with dissolve
            return "a4_e1_3"

        "Ofrecer un corazón a la tribu (devolver algo antes de pedir).":
            "{i}Abro el hatillo y dejo caer sobre la ceniza el corazón todavía tibio de la bestia demoníaca que cazamos antes del amanecer. Un pago por adelantado.{/i}"
            gorr "Un prestado que devuelve antes de pedir. Eso no se ve en cien lunas."
            "{i}Vek escupe al suelo y se lanza igual, ciego de orgullo por el gesto. No hay ceremonia: un golpe seco al costado y la espada de Sera conteniendo su caída bastan para que el joven se rinda al borde del fuego.{/i}"
            gorr "La fila te hace hueco esta noche. Siéntate al banquete."
            hide fg sera with dissolve
            hide fg eberardo_poseido with dissolve
            return "a4_e1_4"

        "Contar una historia (el trámite del mundo anterior).":
            "{i}Me siento en cuclillas y les cuento, sin levantar la voz, el trámite del formulario verde: cómo un hombre puede esperar tres meses por un sello que solo sirve para pedir otro sello.{/i}"
            "{i}La tribu entera escucha en silencio. Los hilos de maná se inclinan hacia mí con curiosidad hambrienta. Gorr asiente despacio.{/i}"
            gorr "Buena historia, prestado. Sabes llenar el aire. Pero el aire no empuja la fila, y Vek sigue esperando su turno."
            hide fg sera with dissolve
            hide fg eberardo_poseido with dissolve
            return "a4_e1_3"
