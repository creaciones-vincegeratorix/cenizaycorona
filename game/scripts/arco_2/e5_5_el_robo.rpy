## Arco 2 · Escena 5.5 — Opción B: el robo

label a2_e5_5:
    $ vn_current_scene = "a2_e5_5"
    $ save_name = _("Arco 2 · Opción B: el robo")
    scene bg a2_e5_5 with fade

    "{i}La trastienda del gremio, de noche. La caja de Dagna, con las etiquetas de los encargos. Una vela. Un ruido a la espalda.{/i}"
    show fg eberardo_poseido at left with dissolve
    kn "El gremio de noche es una casa de expendios sin expendio. La caja de Dagna está bajo el mostrador, con una cerradura de latón barata."
    kn "La abro con un alambre y un rezo que el cuerpo hace solo, el rezo de los cerrajeros, que no está en los libros. Dentro: coronas, fichas, un anillo, un reloj de bolsillo, un papel con un nombre. Cojo las coronas y el papel."
    kn "El papel dice: {i}deuda de Corvin, 200 coronas, vencimiento: la luna nueva{/i}. Corvin debe doscientas coronas al gremio. Corvin, que me va a llevar al sur, debe dinero. Eso es una palanca. Eso es un trámite."
    "{i}(a mi espalda, con la pluma en la mano){/i}"
    dagna "El papel, Tomás. Deja el papel."
    kn "Me quedo quieto. La vela tiembla. Dagna no tiene arma, tiene una pluma, y la pluma es más peligrosa, porque la pluma anota."
    ke "Lo estaba leyendo. Me interesa la deuda."
    dagna "Te interesa demasiado. Los que se interesan demasiado por las deudas de los otros suelen tener las propias. Te doy un consejo, y cobro: deja el papel, quédate las coronas, y sal de Ashwick antes de que el papel te queme. ¿Trato?"
    ke "Trato."
    "{i}(anotando){/i}"
    dagna "Eres un ladrón con manos de cura. El mundo está lleno de ti. Lástima que te vayan a colgar."

    return "a2_e6_1"
