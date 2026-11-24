################################################################################
## Escena 2.2 — El ultimátum

label a5_e2_2:
    $ vn_current_scene = "a5_e2_2"
    $ save_name = _("Arco 5 · El ultimátum")
    scene bg a5_e2_2 with fade

    "{i}El pueblo se ha reunido en la plaza, delante de la iglesia. Han dejado las puertas abiertas. Eso es peor que cerrarlas.{/i}"

    "{i}Los demonios forman un semicírculo sin armaduras: escamas, cuernos, magia quieta.{/i}"

    "{i}El capellán, Padre Anselmo, un hombre de sesenta años con las manos temblorosas, sostiene un libro de salmos. A su lado están la alcaldesa y el capitán de la guardia —dos hombres con una lanza rota entre los dos—.{/i}"

    "{i}Los niños están detrás, junto a las madres. Se cuentan: ochenta y siete. No se les hace nada. Se les cuenta.{/i}"

    show fg kazuki_en_vorgath at left with dissolve
    show fg anselmo at right with dissolve

    "{i}El padre Anselmo alza el libro, con la voz de quien ha ensayado la humildad.{/i}"

    anselmo "En el nombre del Padre, del Hijo y del Espíritu Santo. Si han venido a robar, roben. Si han venido a matar, maten. El Señor recoge lo que el Señor da."

    "{i}La voz de Vorgath sale baja, resonando en el pecho.{/i}"

    kv "No he venido a robar. He venido a {i}cosechar{/i}. Su aldea está en el valle equivocado. Valdoria no los defenderá: el rey está a tres semanas de camino y su tesoro está vacío."

    kv "Asura no los defenderá: el príncipe está comprando caballos para una guerra que aún no nombra. La Iglesia no los defenderá: el obispo está vendiendo indulgencias para pagar su nueva viña."

    kv "Están solos. Y yo no soy un ladrón. Soy un recaudador."

    "{i}La alcaldesa responde con la voz rota.{/i}"

    "Alcaldesa" "¿Qué quiere?"

    kv "Trigo, brazos y silencio. Pueden elegir la forma. Tres formas."

    $ _destino_torrava = "a5_e2_3"

    menu:
        "El trato de Torrava. ¿Qué forma tendrá la cosecha?"

        "Trabajo — cuotas de grano y cuadrillas, sin horcas ni ritual":
            $ vn_trato_torrava = "trabajo"
            $ _destino_torrava = "a5_e2_3"

        "Sacrificio — un ritual de sangre; miedo absoluto":
            $ vn_trato_torrava = "sacrificio"
            $ _destino_torrava = "a5_e2_4"

        "Ejemplaridad cruel — ejecutar a los notables ante el pueblo":
            $ vn_trato_torrava = "ejemplaridad"
            $ _destino_torrava = "a5_e2_5"

    "{i}El padre Anselmo baja el libro.{/i}"

    anselmo "Usted habla como un notario del infierno."

    kv "Un notario no tiene infierno. Solo tiene un libro."

    hide fg anselmo with dissolve
    hide fg kazuki_en_vorgath with dissolve
    return _destino_torrava
