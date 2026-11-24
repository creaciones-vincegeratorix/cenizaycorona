################################################################################
## Escena 3.2 — El general Varga

label a5_e3_2:
    $ vn_current_scene = "a5_e3_2"
    $ save_name = _("Arco 5 · El general Varga")
    scene bg a5_e3_2 with fade

    "{i}Varga no es un villano. Varga es un hombre de cincuenta y tres años que perdió a su hermano en la Zona de Conflicto y que hace la guerra como quien firma facturas: sin odio, sin prisa, sin descanso.{/i}"

    show fg varga at center with dissolve

    "{i}Ante el mapa, habla a sus oficiales.{/i}"

    varga "No vamos a atacar el cráter. El cráter es un anzuelo. Vamos a cortar tres cosas: el paso del norte, los graneros de la costa y la carretera de la ceniza. En once inviernos se les cae el imperio solito."

    "Oficial" "¿Once inviernos, señor?"

    varga "Once. Si no tardamos. Si tardamos, doce. La logística no se puede apurar."

    kn "Once inviernos. Otra vez con las cuentas. En este mundo todo el mundo sabe contar y nadie sabe contar bien."

    kn "Anoto: el general Varga y la condesa exiliada hacen las cuentas igual. Anoto: me da miedo."

    hide fg varga with dissolve
    return "a5_e3_3"
