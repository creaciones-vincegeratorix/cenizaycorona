## Arco 1 — Capítulo 6, Escena 6.3: La ventana y el caballo (ruta buena, variante)

label a1_e6_3:
    $ vn_current_scene = "a1_e6_3"
    $ save_name = _("Arco 1 · La ventana y el caballo")
    $ vn_huida_caballo = True
    scene bg a1_e6_3 with fade

    "{i}Ahora. El cuerpo sube al desván, abre la ventana, baja al establo por el tejado. El caballo de Elena es el más rápido. El cuerpo lo ensilla.{/i}"

    "{i}Un vecino, el del corral, ve una sombra y grita. La campana. El cuerpo espolea. El caballo sale por la puerta del corral, que está abierta, y pica a la calle, y la aldea se abre en dos, como una cortina.{/i}"

    show fg duran at center with dissolve

    "{i}Duran sale a la puerta de la casa, con la lanza. El cuerpo pasa junto a él; el cuerpo levanta la mano en un gesto que no sé si es una bendición o un saludo. Duran no lanza. Duran se queda con la lanza en alto, mirando al que fue su cura, y no la lanza.{/i}"

    kn "Anoto: Duran es honrado hasta el final. Anoto: un hombre honrado es un trámite lento, y los trámites lentos se quedan atrás."

    hide fg duran with dissolve

    "{i}El cuerpo cabalga. El caballo salta la verja, cae en el campo, se levanta. La luna. El bosque. El valle. A lo lejos, la Zona de Conflicto, con sus fuegos de campamento.{/i}"

    "{i}El cuerpo no mira atrás. El cuerpo tiene el rosario en la mano y la corona de papel en la bolsa, y el viento le da en la cara de Eberardo, y la cara de Eberardo no llora, porque las caras de los hombres buenos no lloran, y el que va dentro, el que sí llora, no tiene cara.{/i}"

    $ vn_cuerpo = "eberardo"
    $ vn_voz = "kazuki"
    $ vn_aliada = "ninguna"
    $ vn_ruta = "oscura"
    $ vn_bruja = "viva"
    $ vn_humanos = "en_guerra"

    return "arco_2"
