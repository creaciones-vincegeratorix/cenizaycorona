label a4_e3_2:
    $ vn_current_scene = "a4_e3_2"
    $ save_name = _("Arco 4 · Las historias inventadas")
    scene bg a4_e3_2 with fade

    "{i}Aquí empieza lo importante. Kazuki no tiene nada que ofrecer: no tiene ejército, no tiene dinero, no tiene linaje. Lo único que tiene es una boca y dos vidas de material.{/i}"

    show fg eberardo_poseido at left with dissolve
    show fg vorgath at right with dissolve

    kn "Yo fui archivador. Archivaba crímenes en carpetas y las carpetas iban a un armario y el armario iba a un sótano y el sótano a nadie."

    kn "Lo que aprendí en aquel sótano es que a la gente no le interesa la verdad: le interesa que le cuenten algo mientras le llenan la copa. Yo sé llenar copas. Llené copas veintisiete años."

    "{i}Y cuenta. Cuenta lo que no se puede contar y lo disfraza de fábula.{/i}"

    ke "En un país lejano hay una oficina donde los hombres pasan la vida entera metidos en una caja de cristal, y cada uno tiene un número, y el número se pone viejo, y cuando el número se pone viejo lo sacan de la caja y lo tiran a un contenedor."

    "{i}Vorgath se inclina hacia adelante, interesado de verdad.{/i}"

    vorgath "¿Y qué comen?"

    ke "Pan de papel. Beben tinta. Se casan con un sello de goma."

    "{i}Vorgath se ríe con una risa que mueve el aire del salón.{/i}"

    vorgath "¡Está usted loco! ¿Y eso existe?"

    kn "Existe. Existe y yo me morí allí. Pero a la gente le gusta creer que lo invento. La mentira se digiere mejor si sabe a mentira."

    "{i}Y sigue. Cuenta otra y otra: un país donde los trenes se comen a la gente, un país donde las niñas tienen números —y aquí la voz se le quiebra un pelo, un pelo nada más, y Vorgath no lo nota o finge no notarlo—, un país donde uno puede morir dos veces.{/i}"

    "{i}Al final de la noche, con la copa vacía, Vorgath se queda pensativo.{/i}"

    vorgath "Usted me está vendiendo algo, padre. Y lo peor es que me lo está vendiendo bien."

    menu:
        "{i}Qué contarle a Vorgath antes del golpe.{/i}"

        "La historia de las cinco.":
            $ vn_conto_cinco_vorgath = True
            "{i}Le cuento, sin nombres y sin detalles, que en aquel otro país fui condenado por cinco. Lo digo con la misma voz plana con la que se lee un recibo.{/i}"
            "{i}Vorgath se queda callado un rato largo, con los seis dedos quietos sobre el brazo de hueso del trono.{/i}"
            vorgath "Por fin alguien que no viene a darme clases de moral."

        "La historia del trámite.":
            $ vn_conto_cinco_vorgath = False
            "{i}Le cuento lo del certificado de defunción, las firmas, los sellos y la burocracia de morir en regla.{/i}"
            "{i}Vorgath ríe a carcajadas hasta que tiembla la ceniza del suelo y pide que se la cuente otra vez mañana al escribano.{/i}"

        "Nada de verdad (solo fábulas).":
            $ vn_conto_cinco_vorgath = False
            "{i}Me guardo cada pedazo real y le ofrezco solo fábulas inventadas sobre ciudades de cristal y máquinas de hierro.{/i}"
            "{i}Vorgath sonríe con cortesía intacta. Sospechará un poco más tarde, pero no esta noche.{/i}"

    hide fg vorgath with dissolve
    hide fg eberardo_poseido with dissolve

    return "a4_e3_3"
