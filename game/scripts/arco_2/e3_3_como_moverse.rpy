## Arco 2 · Escena 3.3 — Decisión: cómo moverse en el gremio

label a2_e3_3:
    $ vn_current_scene = "a2_e3_3"
    $ save_name = _("Arco 2 · Decisión: cómo moverse en el gremio")
    scene bg a2_e3_3 with fade

    "{i}La mesa del carro de cerveza. Dagna, con la libreta. El tablón detrás.{/i}"
    show fg eberardo_poseido at center with dissolve
    kn "Tengo la ficha de cobre y el cartel con mi cara. Si me quedo en el gremio, me ven; si me ven, me recuerdan; si me recuerdan, el cartel y yo nos encontramos."
    kn "Si me voy, no tengo acceso a los encargos, y sin encargos no hay excusa para moverme por la ciudad. Hay una tercera vía: hablar con Dagna, que lo anota todo, y venderle algo que valga más que cincuenta coronas."

    menu:
        kn "Tengo la ficha de cobre y el cartel con mi cara en la pared."

        "Registrarse y quedarse, curando a los de rango F, pasando desapercibido.":
            return "a2_e3_4"

        "No quedarse. Ir directo a Corvin y cerrar el trato de la caravana.":
            $ vn_trato_corvin = True
            return "a2_e3_5"

        "Venderle a Dagna información sobre un monstruo C a cambio de protección y un nombre limpio.":
            return "a2_e3_6"
