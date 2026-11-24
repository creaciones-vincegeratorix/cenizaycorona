## Arco 1 — Capítulo 1, Escena 1.3: El primer oficio

label a1_e1_3:
    $ vn_current_scene = "a1_e1_3"
    $ save_name = _("Arco 1 · El primer oficio")
    scene bg a1_e1_3 with fade

    "{i}Carretera. Un sol blanco, sin calor. El cuerpo camina solo; yo voy dentro. A cada rato, la mano hace la cruz al pasar junto a una ermita. A cada rato, la cabeza se descubre al pasar junto a un muerto.{/i}"

    kn "Camino y me invento un fichero. Nombre: Eberardo de Liria. Edad: cuarenta años, según la voz de la molinera y según la rigidez de las rodillas. Oficio: sacerdote sanador de la parroquia de Liria, miembro menor de la Iglesia de Milis."

    kn "Estado civil: casado con Mara, con la que tiene dos hijas: Elena, dieciséis, y Luz, ocho. Dirección: una casa de adobe con una higuera, a dos días de la Zona de Conflicto."

    kn "Deudas: el diezmo atrasado, una vaca que no da leche, un vecino que le debe tres monedas. Enemigos: nadie importante; la guerra, que está cerca."

    kn "Hábitos: reza en voz alta, canta en la mesa, come el pan con la corteza, duerme del lado izquierdo. Datos del cuerpo: una cicatriz en la mano izquierda, treinta y dos dientes, un grano en la nuca, una tendinitis en el hombro derecho que responde al cambio de tiempo."

    kn "Nota mental: me he puesto un traje a medida de otro hombre. Nota mental: el traje tiene un inquilino."

    "{i}El cuerpo se detiene junto a una fuente. El cuerpo se arrodilla. El cuerpo bebe. El agua está fría y sabe a hierro. El cuerpo mira el agua y el agua devuelve una cara.{/i}"

    "{i}En la fuente hay un tratante de ganado, con una herida abierta en la pierna, de las de caballo que cocea. El tratante se ha desmontado, intenta limpiarse. Ve al sacerdote. Se quita el sombrero.{/i}"

    "El tratante" "Padre. Si el padre tiene un momento... es la herida, se me ha abierto de nuevo. El médico del pueblo me la cosió y la costura se ha roto."

    "{i}El cuerpo mira la herida. La mano del cuerpo ya se ha levantado. La boca del cuerpo ya se ha abierto. Puedo dejar que el trámite siga, o puedo apretar la mandíbula y negarme.{/i}"

    menu:
        "El primer oficio: ¿qué hacer con el tratante?"

        "Dejar que el cuerpo cure al tratante":
            return "a1_e1_4"

        "Negarte; que el cuerpo decida por ti":
            return "a1_e1_5"
