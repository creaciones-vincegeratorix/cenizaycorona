################################################################################
## Escena 4.1 — El barco de la condesa Romelia

label a5_e4_1:
    $ vn_current_scene = "a5_e4_1"
    $ save_name = _("Arco 5 · El barco de Romelia")
    scene bg a5_e4_1 with fade

    "{i}Romelia no tiene ejército, no tiene tierras y no tiene a nadie. Lo que tiene es una libreta, una memoria de elefante y un apellido que todavía abre puertas. Vive en un barco porque los puertos son el único sitio donde un exiliado puede trabajar sin que lo maten.{/i}"

    show fg romelia at center with dissolve

    "{i}Dicta a su secretaria, sin levantar la vista del papel.{/i}"

    romelia "Carta al gremio de mercaderes de Ashwick. Texto: \"Señores: el demonio les va a pedir el doble de lo que les pido yo, y cuando se lo den les va a pedir el triple. Yo solo pido un ocho por ciento y una respuesta en nueve días. Firmado: Romelia, que no tiene nada.\""

    "Secretaria" "¿Pongo lo de \"que no tiene nada\"?"

    romelia "Póngalo. La gente confía en los que no tienen nada. Es lo único que le queda bien a la pobreza."

    "{i}Romelia no es maga. Romelia no tiene espada. Romelia es la que sostiene la guerra, y esa es la frase más peligrosa de este mundo, porque las guerras no las ganan los héroes: las ganan las mujeres que llevan la contabilidad.{/i}"

    "{i}En el cráter, leyendo un informe, Kazuki toma nota.{/i}"

    kn "Anoto: se llama Romelia. Anoto: tiene una libreta. Anoto: me ha hecho la cuenta de los once inviernos."

    kn "Anoto: la condesa y el general son la misma persona con dos caras. Anoto: esto no va a salir bien."

    hide fg romelia with dissolve
    return "a5_e4_2"
