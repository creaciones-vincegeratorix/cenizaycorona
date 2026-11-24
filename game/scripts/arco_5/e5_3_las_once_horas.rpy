################################################################################
## Escena 5.3 — Las once horas

label a5_e5_3:
    $ vn_current_scene = "a5_e5_3"
    $ save_name = _("Arco 5 · Las once horas")
    scene bg a5_e5_3 with fade

    "{i}A las once de la noche, la Coalición se repliega. No ha perdido: ha aguantado, y aguantar en este mundo es ganar. Varga se va por el camino viejo, con su artillería a salvo, con sus cuentas bien hechas.{/i}"

    show fg varga at center with dissolve

    "{i}Mirando atrás, le habla a un oficial.{/i}"

    varga "Han ganado ustedes el valle. Yo les he ganado el invierno. Mañana veremos quién de los dos ha hecho un buen negocio."

    hide fg varga with dissolve

    "{i}Y se va. Y tiene razón. Y esa es la peor parte.{/i}"

    show fg kazuki_en_vorgath at center with dissolve

    "{i}En el campo, entre los muertos, con la niebla bajándose, Kazuki hace balance.{/i}"

    kn "Anoto: hemos ganado y hemos perdido. Anoto: las dos cosas a la vez, en la misma frase, en el mismo campo."

    kn "Anoto: esto es exactamente lo que pasa en las filas del banco: uno avanza un puesto y pierde la tarde."

    hide fg kazuki_en_vorgath with dissolve
    return "a5_e6_1"
