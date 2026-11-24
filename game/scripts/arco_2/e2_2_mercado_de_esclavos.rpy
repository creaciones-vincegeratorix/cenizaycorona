## Arco 2 · Escena 2.2 — El mercado de esclavos

label a2_e2_2:
    $ vn_current_scene = "a2_e2_2"
    $ save_name = _("Arco 2 · El mercado de esclavos")
    scene bg a2_e2_2 with fade

    "{i}Una plaza empedrada con corrales de madera. Carteles con edades y precios. Un tratante que grita. Una madre que no grita.{/i}"
    show fg eberardo_poseido at center with dissolve
    kn "El mercado de esclavos está junto al puerto, porque el esclavo es una mercancía que viaja mejor por mar que por tierra, y porque el olor del mar disimula el del corral."
    kn "Hay corrales de madera con números pintados, y dentro de los corrales hay gente con los tobillos unidos por una cadena, y los carteles dicen la edad, la raza, la resistencia, el precio."
    kn "Un hombre con una pipa va de corral en corral, levantando las barbillas, mirando los dientes, como un tratante de vacas. Lo hace con calma. Lo hace con la calma de quien tiene un trámite."
    kn "Hay una madre sentada en el suelo con una niña contra el pecho. La niña no llora. Eso es lo peor: que no llore."
    kn "Los niños que lloran se venden peor, porque el llanto cansa, y por eso los tratantes los dejan quietos, con una mano sobre la boca."
    kn "La niña no llora y la madre mira al frente, a un punto que no está en el mercado, y yo paso de largo, porque si me quedo mirando voy a tener que pensar, y si pienso voy a tener que hacer algo, y si hago algo me van a matar."
    kn "Esa es la regla de la casa. Esa es la regla de todas las casas."
    kn "Un tratante me corta el paso. Es un hombre gordo, con un anillo en cada dedo y el sudor brillante."
    "Tratante" "¡Padre! ¿Padre, por aquí? ¿Un rezo, una bendición para la mercancía? Que no se pudra, que no se muera, que suba de precio. ¿Ve? La de los ojos verdes, es de primera. La madre, la de al lado, la doy por el mismo precio si se lleva las dos."
    "Tratante" "¿Qué me dice, padre?"
    "{i}(la voz del cuerpo, cansada){/i}"
    ke "Que Dios te perdone."
    "{i}(riéndose){/i}"
    "Tratante" "¡Eso ya lo doy por hecho! La pregunta es si lo hace antes o después de cobrar."
    kn "Me río. Su risa se me pega como el barro. Sigo andando."

    return "a2_e2_3"
