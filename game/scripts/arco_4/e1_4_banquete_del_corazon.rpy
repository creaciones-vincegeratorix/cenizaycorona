label a4_e1_4:
    $ vn_current_scene = "a4_e1_4"
    $ save_name = _("Arco 4 · El banquete del corazón")
    scene bg a4_e1_4 with fade

    "{i}El fuego se reaviva. La tribu cocina lo que queda de Vek: no el corazón, que es del vencedor, sino la carne, que se reparte. El banquete es silencioso. Los demonios comen como quien reza: con la cabeza baja, sin hablar, con las manos llenas.{/i}"

    "{i}Yo estoy sentado junto a Gorr. Sera está a mi lado, muy quieta, con el plato lleno y sin tocar.{/i}"

    show fg eberardo_poseido at left with dissolve
    show fg sera at right with dissolve

    gorr "¿Por qué no comes, prestado?"

    ke "No tengo hambre."

    gorr "Mentira. Los Ojos Demoníacos te delatan: tu hilo tiembla cuando miras la carne. Eres un demonio nuevo y todavía te crees que no eres un demonio. Eso es gracioso. Los viejos nos reímos de los nuevos que se creen nuevos."

    "{i}Sera me habla en voz baja, sin mirarme.{/i}"

    sera "Come. Si no comes, sospechan."

    ke "Que sospechen."

    "{i}Su réplica cae seca, tajante.{/i}"

    sera "No. Aquí sospechar es morir. Yo ya morí una vez de hambre, en un tejado de la Zona de Conflicto, y no pienso morir otra. Come."

    "{i}Comemos. La carne sabe a humo y a sal. No digo más. No voy a describir lo que se siente al comer a un demonio que habló contigo una hora antes. El lector que haya llegado hasta aquí ya sabe lo que es comer a alguien. Todos comemos a alguien cada día.{/i}"

    "{i}Después del banquete, los demonios cuentan historias. Las historias de los demonios no son como las humanas: no tienen moraleja, no tienen héroe. Tienen un plato. Una historia es \"alguien se comió a alguien y le supo a esto\".{/i}"

    "{i}Gorr cuenta la de Kishirika, el antiguo emperador, el que se comió a mil héroes y a una diosa y que todavía está en el fondo del cráter, dicen, masticando.{/i}"

    "{i}La tribu escucha con los ojos cerrados. Los Ojos Demoníacos, aun cerrados, ven los hilos de las historias: cada recuerdo es un hilo que sale del que cuenta y entra en el que escucha.{/i}"

    "{i}Cuando Gorr nombra a Kishirika, todos los hilos se inclinan hacia el norte, hacia el cráter, como si el cráter los llamara.{/i}"

    "{i}Gorr baja la voz.{/i}"

    gorr "Allí es donde vais. Lo sé. Todos los que suben en la fila van al cráter, al castillo de Vorgath. Vorgath el Cortés, Vorgath el Anfitrión, Vorgath el que guarda la puerta del emperador muerto."

    gorr "No sé qué quiere un prestado como tú con Vorgath. Pero te diré una cosa, porque la fila te ha aceptado y la fila no acepta a los que van a morir sin despedirse: Vorgath no mata a los que le cuentan algo nuevo."

    gorr "Vorgath se aburre. Y lo que mata aquí no es la crueldad, que es un adorno. Lo que mata es el aburrimiento."

    menu:
        "{i}Qué contarle a la tribu antes de partir.{/i}"

        "Una fábula inventada (el zorro que se comió la luna).":
            "{i}Invento sobre la marcha la historia de un zorro hambriento que subió a un tejado, se tragó la luna entera y descubrió que brillar por dentro no quita el frío.{/i}"
            "{i}La tribu aplaude golpeando las piedras con los nudillos. Es un buen ensayo para Vorgath.{/i}"
            gorr "Eso le gustará."

        "Una mentira de tu vida pasada (un recuerdo falso de oficina, con nombres).":
            "{i}Fabrico un recuerdo que nunca ocurrió: un jefe amable, una fiesta de despedida, nombres tomados al azar de un listín viejo.{/i}"
            "{i}La tribu no se ríe. Los hilos de la historia salen torcidos; los Ojos Demoníacos no mienten tan bien cuando el que cuenta tampoco se cree la carne del relato.{/i}"

        "Un trámite del mundo anterior (cómo se pedía un subsidio).":
            "{i}Les recito paso a paso cómo se pedía un subsidio: la ventanilla tres, el sello azul, la espera de seis semanas y la carta que deniega la solicitud por falta de un timbre.{/i}"
            gorr "Sagrado. Esto es sagrado."
            "{i}La fila entera adopta los pasos del formulario como un canto monótono alrededor de las brasas.{/i}"

    hide fg sera with dissolve
    hide fg eberardo_poseido with dissolve

    return "a4_e1_5"
