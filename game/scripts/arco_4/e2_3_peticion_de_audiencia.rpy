label a4_e2_3:
    $ vn_current_scene = "a4_e2_3"
    $ save_name = _("Arco 4 · La petición de audiencia")
    scene bg a4_e2_3 with fade

    "{i}La burocracia demoníaca es peor que la humana porque además es antigua. Hay un escribano de la raza Migurd que lleva cuatrocientos años haciendo el mismo formulario.{/i}"

    show fg eberardo_poseido at left with dissolve
    show fg sera at right with dissolve

    "{i}El escribano habla sin levantar la vista del pergamino.{/i}"

    "Escribano" "Motivo de la audiencia."

    ke "Quiero presentarme ante el Señor Vorgath."

    "Escribano" "Motivo."

    ke "Ese es el motivo."

    "{i}El escribano moja la pluma y anota con trazo metódico.{/i}"

    "Escribano" "Motivo: el motivo."

    "{i}Sera, detrás, se ríe por primera vez en semanas. Es un sonido corto, seco, que le suena a ella misma raro y se le corta.{/i}"

    menu:
        "{i}Cómo entrar en la corte.{/i}"

        "Comprar la audiencia (tres barras de sangre seca y una promesa).":
            $ vn_a4_entrada_corte = "comprar"
            "{i}Deposito tres barras de sangre seca sobre la mesa de piedra y firmo una promesa con tinta de ceniza. El escribano estampa un sello de hueso. Entramos por la puerta grande, con nombre y con firma.{/i}"

        "Colarse por los sirvientes (por la cocina del castillo).":
            $ vn_a4_entrada_corte = "colarse"
            "{i}Dejamos al escribano con su formulario a medio llenar y rodeamos los muros por el pasaje de las cocinas. Entramos entre carros de sal y humo, sin nombre, sin firma y con un cuchillo escondido bajo la manga.{/i}"

        "Retar a alguien de la corte (duelo en la plaza del cráter).":
            $ vn_a4_entrada_corte = "retar"
            "{i}Salgo a la plaza del cráter y señalo a un heraldo con coraza de escamas. El duelo dura menos que un trámite y deja ceniza roja sobre las losas: es más rápido y deja más rastro, pero abre las puertas de golpe.{/i}"

    "{i}Sea cual sea la elección, al final del capítulo 2 hay una puerta y detrás de la puerta hay un salón y en el salón hay un trono.{/i}"

    hide fg sera with dissolve
    hide fg eberardo_poseido with dissolve

    return "a4_e3_1"
