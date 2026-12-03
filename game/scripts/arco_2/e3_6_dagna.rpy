## Arco 2 · Escena 3.6 — Dagna, Opción C

label a2_e3_6:
    $ vn_current_scene = "a2_e3_6"
    $ save_name = _("Arco 2 · Dagna, Opción C")
    scene bg a2_e3_6 with fade

    "{i}La trastienda del gremio. Una mesa de roble, una lámpara de aceite. Dagna, con la libreta y una pluma. Un mapa de la Zona de Conflicto.{/i}"
    show fg eberardo_poseido at left with dissolve
    dagna "¿Un monstruo C en las salinas? ¿Y tú lo sabes y no lo has cazado?"
    ke "Yo no cazo. Yo curo. Sé dónde está porque la gente que viene a que la cure me habla. Puedo darle el sitio, la hora, el tipo. A cambio, quiero que el gremio me deje en paz y que el nombre de Tomás no aparezca junto al de Eberardo."
    "{i}(anotando){/i}"
    dagna "Tú no eres Tomás. Tomás no tiene la mano de un sanador de la Iglesia y la cara de un cartel de Liria. Pero me da igual quién seas. Lo que me importa es si lo que me vendes es verdad. Si es verdad, te doy el nombre limpio."
    dagna "Si es mentira, te doy la celda. ¿Trato?"
    ke "Trato."
    "{i}(sin levantar la vista){/i}"
    dagna "Entonces habla. Que anote."
    kn "Hablo. Dagna anota. Dagna anota y, por primera vez, sonríe, que es peor que cuando no sonríe."

    return "a2_e3_7"
