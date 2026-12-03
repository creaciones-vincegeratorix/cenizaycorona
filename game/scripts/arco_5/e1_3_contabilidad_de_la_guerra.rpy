################################################################################
## Escena 1.3 — La contabilidad de la guerra

label a5_e1_3:
    $ vn_current_scene = "a5_e1_3"
    $ save_name = _("Arco 5 · La contabilidad de la guerra")
    scene bg a5_e1_3 with fade

    "{i}Kazuki se queda solo en la estancia. Una lámpara de maná. Un escritorio de madera petrificada. Libros de contabilidad: el de Zarn, el de Kurama, el de los esclavos.{/i}"

    "{i}La mano grande de Vorgath escribe con una pluma diminuta, y la letra sale torcida, humana, como la de un niño. En la pared, la sombra del cuerpo se proyecta enorme, y por un momento la sombra hace un gesto que la mano no hace: se lleva la copa a los labios con una cortesía perfecta.{/i}"

    show fg kazuki_en_vorgath at center with dissolve

    "{i}Hablo en voz alta, para nadie.{/i}"

    kv "Carretas: ciento doce. Mulas: doscientas cuarenta. Toneles de agua: sesenta. Días de marcha hasta la costa: nueve. Bocas que alimentar en ruta: seis mil."

    kv "Cadena por esclavo: ocho eslabones. Grillete por esclavo: dos. Comida de esclavo: medio pan y un puñado de sal. El cuerpo humano aguanta cuarenta días sin morir y treinta sin rendir."

    kv "El demonio aguanta más, pero el demonio cuesta más. Un orco cuesta tres veces lo que cuesta un humano esclavo. Un humano esclavo cuesta tres veces lo que cuesta un humano libre, pero el libre no trabaja."

    kv "La ecuación es simple. La ecuación siempre es simple. Lo que no es simple es el olor."

    "{i}Pausa. Fuera, un grito lejano, el de un monstruo menor que ha cometido una imprudencia. Un chasquido. Silencio.{/i}"

    kv "Sera dice que huelo a moneda vieja. Yo huelo a papel mojado. El inquilino huele a vino tinto y a incienso. Los tres olemos a lo mismo: a algo que se paga."

    show fg kazuki_en_vorgath at left with dissolve
    show fg sera_demonio at right with dissolve

    "{i}Sera entra sin llamar. Trae dos copas. Se sienta en el suelo, no en la silla. El cuerpo de Vorgath se sienta a su lado, y la losa, por un instante, parece pequeña.{/i}"

    sera "¿Ha decidido ya la presa?"

    kv "No. Decido mañana. Decido siempre mañana. Es la única costumbre que me queda de oficina."

    "{i}Sera sostiene la copa en la mano, sin beber.{/i}"

    sera "Antes de que usted llegara, yo dormía en puentes. En puertos. En casas de hombres que me miraban como se mira un caballo cansado."

    sera "Ahora duermo en una guarida de demonios, y los demonios me miran como se mira una espada. Es peor. Es mejor. No sé."

    kv "No me consueles. No te consueles. Es una orden."

    "{i}Sonríe, rota.{/i}"

    sera "Sí, señor."

    scene black with fade

    "{i}Nos acostamos. No lo cuento. El cuerpo de Vorgath es cortés incluso en la cama, y esa cortesía es peor que cualquier crueldad.{/i}"

    scene bg a5_e1_3 with fade
    show fg kazuki_en_vorgath at center with dissolve

    "{i}A la mañana, el inquilino deja una frase escrita en el margen del libro de cuentas, con la letra perfecta de un general muerto: \"El hambre es la única logística honesta\". La borro. La vuelvo a leer. La dejo.{/i}"

    kv "Mañana elegiremos la primera aldea. Hoy he aprendido una cosa: un imperio no se construye con magia. Se construye con pan, con mulas, con la paciencia de un contable y con la disposición a ensuciarse las manos."

    kv "Yo ya no tengo manos. Tengo garras. Sirven para lo mismo."

    hide fg kazuki_en_vorgath with dissolve
    return "a5_e2_1"
