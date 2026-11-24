## Arco 2 · Escena 2.6 — El Grifo Roto, Opción C

label a2_e2_6:
    $ vn_current_scene = "a2_e2_6"
    $ save_name = _("Arco 2 · El Grifo Roto, Opción C")
    scene bg a2_e2_6 with fade

    "{i}Una taberna oscura, con serrín en el suelo y humo de grasa. Un mercader borracho con una bolsa que suena.{/i}"
    show fg eberardo_poseido at center with dissolve
    kn "El borracho es un mercader de cuero que ha ganado el día en las cartas. Tiene la bolsa llena de coronas de la Coalición, nuevas, con la cara del rey que sea."
    kn "Se sienta a mi lado y me habla de su hija, de que su hija quiere monjas, de que él quiere un rezo. Yo le doy el rezo."
    kn "El cuerpo hace el signo, el borracho cierra los ojos, y yo le cojo la bolsa con la otra mano, la que no reza, y me la meto en la alforja. Fácil. Un trámite de dedos. La bolsa pesa."
    kn "El borracho sigue con los ojos cerrados, rezando, y yo me levanto y me voy, y al pasar por la puerta oigo al tabernero reírse, y sé que el tabernero ha visto, y sé que el tabernero va a cobrar por no haber visto."
    kn "Eso es Ashwick: todo el mundo cobra por no haber visto algo."
    kn "Nota: el tabernero, el trago, la bolsa, el testigo. Cuatro apuntes. Cuatro formas de que la bolsa se vuelva una soga."

    return "a2_e2_7"
