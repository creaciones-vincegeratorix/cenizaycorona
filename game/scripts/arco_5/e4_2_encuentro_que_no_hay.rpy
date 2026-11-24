################################################################################
## Escena 4.2 — El encuentro que no hay

label a5_e4_2:
    $ vn_current_scene = "a5_e4_2"
    $ save_name = _("Arco 5 · El encuentro que no hay")
    scene bg a5_e4_2 with fade

    "{i}Una noche, en una taberna fronteriza que pertenece a los dos bandos a la vez porque pertenecer a uno solo es mal negocio, Sera se sienta a tomar vino y al otro lado de la mesa está la condesa.{/i}"

    "{i}No se conocen. No se presentan. Sera tiene la espada al hombro; Romelia tiene la libreta en la mesa.{/i}"

    show fg romelia at left with dissolve
    show fg sera_demonio at right with dissolve

    "{i}Romelia habla sin levantar la vista.{/i}"

    romelia "¿De qué lado está?"

    sera "Del mío."

    "{i}Romelia apunta algo en la libreta.{/i}"

    romelia "Bien. Yo del mío. Así nos entendemos las dos."

    "{i}Silencio. Las dos beben.{/i}"

    "{i}Al levantarse, ya en la puerta, Sera se detiene un segundo.{/i}"

    sera "Oye. Varga va a cortar la carretera de la ceniza en primavera. No en el paso del norte: en el vado de Torrava. Lo sabe porque le he dejado una carta falsa y él la ha creído porque los hombres honrados creen las cartas."

    "{i}Romelia sigue escribiendo, sin mirarla.{/i}"

    romelia "¿Y por qué me lo dice?"

    sera "Porque usted hace las cuentas bien y a mí me fastidia que la guerra se gane por una cuenta mal hecha."

    hide fg sera_demonio with dissolve

    "{i}Sera se va. Romelia termina de escribir la línea, la tacha, la vuelve a escribir, y al final la arranca y se la mete en la boca, que es lo que hace Romelia con lo que no se atreve a firmar.{/i}"

    hide fg romelia with dissolve
    return "a5_e4_3"
