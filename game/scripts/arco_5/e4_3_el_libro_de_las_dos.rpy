################################################################################
## Escena 4.3 — El libro de las dos

label a5_e4_3:
    $ vn_current_scene = "a5_e4_3"
    $ save_name = _("Arco 5 · El libro de las dos")
    scene bg a5_e4_3 with fade

    "{i}Mientras tanto, en el cráter, Sera lleva su propio libro. Y en ese libro hay una lista que nadie más ha hecho.{/i}"

    show fg kazuki_en_vorgath at left with dissolve
    show fg sera_demonio at right with dissolve

    "{i}Se lo enseña a Kazuki, sobre la mesa de obsidiana.{/i}"

    sera "Los niños de Torrava. Los de las marcas de la muñeca. Cuarenta y siete. He puesto el nombre de los que supe y una raya para los que no."

    kn "Cuarenta y siete rayas. Anoto: la señora de la maldad lleva la contabilidad de la maldad."

    kn "Anoto: eso no lo hace nadie. Anoto: eso lo hacen los santos y los locos y ella no es ni lo uno ni lo otro y por eso le tiembla la mano."

    kv "¿Para qué?"

    sera "Para el final. Para cuando se acabe esto, que se va a acabar, porque todo se acaba, y para que no se acabe sin que nadie sepa cuántos fueron."

    "{i}Kazuki no contesta. Le quita el libro de las manos, se lo pone en su escritorio, y esa noche no puede dormir.{/i}"

    "{i}No puede dormir porque el libro tiene rayas y las rayas son números y los números no se le van de la cabeza, igual que la cifra de los cinco no se le fue nunca.{/i}"

    menu:
        "El trato de Torrava. ¿Qué política regirá el imperio sobre las aldeas humanas?"

        "Trato: trabajo — viven, pagan tributo y trabajan":
            $ vn_trato_torrava = "trabajo"
            "{i}Los aldeanos viven, pagan tributo y trabajan. La resistencia crece despacio.{/i}"
            hide fg sera_demonio with dissolve
            hide fg kazuki_en_vorgath with dissolve
            return "a5_e5_1"

        "Trato: sacrificio — tomar el maná del pueblo entero":
            $ vn_trato_torrava = "sacrificio"
            "{i}Se toma el maná del pueblo entero. Ganancia inmediata, ruina moral total.{/i}"
            hide fg sera_demonio with dissolve
            hide fg kazuki_en_vorgath with dissolve
            return "a5_e5_1"

        "Trato: ejemplaridad cruel — gobernar por el miedo":
            $ vn_trato_torrava = "ejemplaridad"
            "{i}Se deja una escena que todos recordarán. El imperio crece por miedo y el miedo dura dos años.{/i}"
            hide fg sera_demonio with dissolve
            hide fg kazuki_en_vorgath with dissolve
            return "a5_e5_1"
