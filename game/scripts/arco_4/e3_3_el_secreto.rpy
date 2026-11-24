label a4_e3_3:
    $ vn_current_scene = "a4_e3_3"
    $ save_name = _("Arco 4 · El secreto")
    scene bg a4_e3_3 with fade

    "{i}Ya tarde, con las luces del cráter encendidas, Vorgath baja la voz. Y cuando Vorgath baja la voz, el salón entero se encoge.{/i}"

    show fg eberardo_poseido at left with dissolve
    show fg vorgath at right with dissolve

    vorgath "¿Sabe por qué llevo quinientos años en este trono, padre? No es por la fuerza. Hay demonios más fuertes que yo en este mismo continente. Es por una cosa que aprendí en una guerra que usted no conoce. Se llama la Transposición de Alma."

    "{i}Kazuki no se mueve. El corazón del cuerpo, ese traidor, se acelera solo.{/i}"

    vorgath "Cuando un cuerpo se agota, se puede pasar a otro. No a cualquiera: hace falta un recipiente dispuesto, o un alma arrancada, y hace falta hambre, padre, mucha hambre, la clase de hambre que usted ya conoce aunque no lo sepa."

    vorgath "Yo me he pasado cuatro veces. Cuatro cuerpos. El primero era un pastor. El segundo, una cosa que no le voy a describir. El tercero, mi propio hijo. El cuarto, este."

    kn "El tercero era su propio hijo. Anoto. Anoto y no respiro."

    "{i}Vorgath habla con una ternura horrible.{/i}"

    vorgath "Lo hice por el bien del continente. Los bienes del continente se pagan con lo que haya que pagar. Usted lo entiende mejor que nadie, padre. Usted lo entiende desde el otro mundo."

    kn "Me ha mirado al decir \"el otro mundo\". O no. O sí. O la luz del cráter hace cosas raras con las pupilas y yo ya no sé distinguir una mirada de un reflejo."

    $ vn_cuerpo = "demonio_mayor"
    $ vn_voz = "kazuki"
    $ vn_aliada = "sera"
    $ vn_ruta = "oscura"

    hide fg vorgath with dissolve
    hide fg eberardo_poseido with dissolve

    return "a4_e4_1"
