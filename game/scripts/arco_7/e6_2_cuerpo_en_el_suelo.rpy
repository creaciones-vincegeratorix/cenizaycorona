label a7_e6_2:
    $ vn_current_scene = "a7_e6_2"
    $ save_name = _("Final Malo 6 · El cuerpo en el cráter")
    scene bg a7_e6_2 with fade

    show fg sera at center with dissolve

    "{i}Alguien que pasa encuentra a dos personas que eran una sola y que ahora son ninguna. Sera está al lado, tomándoles la mano a las dos a la vez, y no sabe cuál de las dos es la que quiere que despierte.{/i}"

    sera "{i}(Al oído, bajito){/i} Despierta uno. Solo uno. Da igual cuál. Uno."

    "{i}Nadie despierta.{/i}"

    kn "Interesante la cuestión de los límites. Interesante que el límite no esté en el hueso ni en la sangre sino en el sitio donde uno deja de ser uno y empieza a ser dos y luego tres y luego ninguno."

    kn "Yo fui uno, luego fui dos, luego fui tres con una niña que pedía que la matasen y ahora soy ninguno y ninguno es una palabra que no tiene plural porque no da para tanto."

    "{i}El cuerpo se queda dormido veintidós años. Sera lo cuida veintidós años porque no se le ocurre nada mejor que cuidar y porque cuidar es quedarse quieta y ella se queda quieta muy bien.{/i}"

    sera "{i}(Al año veintitrés, ya con canas, ya con la espada oxidada en la pared){/i} Bueno. Hoy no tampoco."

    hide fg sera with dissolve
    scene black with fade

    "{i}El cráter no hace ruido. El cráter nunca hace ruido.{/i}"

    $ vn_cuerpo = "muerto"
    $ vn_voz = "mixta"
    $ vn_bruja = "viva"
    $ vn_humanos = "en_guerra"
    $ vn_final_alcanzado = _("Final Malo 6 — Locura final")

    return "fin_historia"
