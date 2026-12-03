################################################################################
## Escena 2.2 — El consejo de guerra, mediodía

label a6b_e2_2:
    $ vn_current_scene = "a6b_e2_2"
    $ save_name = _("Arco 6b · El consejo de guerra")
    scene bg a6b_e2_2 with fade

    "{i}Una sala larga, un mapa de cinco continentes clavado en la pared con alfileres rojos. Los alfileres rojos ganan. Hay tantos que la pared parece una herida.{/i}"

    liora "{i}(con un puntero de madera){/i} La Zona de Conflicto ha caído. Ashwick, el mercado de esclavos, está en manos del enemigo. El valle de Brumalbajo, ocupado."

    liora "La Carretera de la Espada Santa, cortada. Lo único que nos separa del cráter son tres puertos y la Condesa Romelia."

    elia "{i}(con la túnica blanca, la voz suave){/i} Y la voluntad de la Iglesia. Sin ella, los puertos no bastan."

    liora "La Iglesia no paga las flechas, Elia."

    elia "La Iglesia paga las oraciones. Y las oraciones mantienen la moral."

    liora "La moral no detiene una carga de demonios."

    elia "{i}(sonriendo){/i} Todavía no. Cuando el Héroe marche, la moral hará milagros."

    show fg ren at center with dissolve

    ren "{i}(desde la esquina, con la voz pequeña){/i} ¿Y las aldeas? ¿Las que están esclavizadas? ¿Las liberamos primero o...?"

    elia "Las aldeas son un problema de logística, no de fe."

    liora "{i}(golpeando el mapa con el puntero){/i} Las aldeas son personas. Se liberan primero. Y si tu Inquisición quiere purificar a los que han comido carne de demonio, te vas a tener que purificar a ti sola, porque no voy a quemar a un niño por hambre."

    elia "{i}(sin sonreír){/i} Entonces, Alteza, usted será responsable de la mancha."

    liora "Ya lo soy. De muchas."

    "{i}Elia se levanta. Se va con dos acólitos. En la puerta, se vuelve.{/i}"

    elia "La Iglesia recordará esta conversación."

    liora "Yo también."

    "{i}Se va. Liora se queda mirando el mapa. Ren se acerca.{/i}"

    ren "¿Tu hermano? ¿El príncipe? ¿Por qué no está?"

    liora "Henri está en el puerto. Organizando la flota. Es su especialidad: organizar cosas que se van."

    ren "¿Te cae mal?"

    liora "No. Me da pena. La pena es peor."

    "{i}Se quita el puntero. En su mano, un papel doblado: una lista de nombres. La mira un segundo y la guarda.{/i}"

    liora "Mañana marchamos. Si quieres decir algo a tu mundo, dilo ahora. No habrá despedidas después."

    ren "No sé qué decirles."

    liora "Entonces eres el más afortunado de los dos."

    hide fg ren with dissolve

    return
