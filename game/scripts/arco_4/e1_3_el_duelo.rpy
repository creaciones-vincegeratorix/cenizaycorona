label a4_e1_3:
    $ vn_current_scene = "a4_e1_3"
    $ save_name = _("Arco 4 · El duelo")
    scene bg a4_e1_3 with fade

    "{i}La hondonada se limpia sola: los demonios apartan las pieles, apagan los fuegos, dejan un círculo de ceniza. No hay reglas escritas. Las reglas son: no magia de tiempo (nadie la tiene), no aliados dentro del círculo, y el perdedor se convierte en el plato.{/i}"

    "{i}Sera se queda fuera, apoyada en una roca, con los ojos demoníacos abiertos. No me mira. Mira el círculo, como si ya hubiera visto este espectáculo muchas veces.{/i}"

    show fg eberardo_poseido at center with dissolve

    ke "Vek es más grande que yo. Es más grande que este cuerpo, que ya era viejo cuando llegué. Pero la fuerza aquí no es masa: es densidad de maná, y los Ojos Demoníacos me dicen que su maná es grueso pero lento, como miel."

    ke "El mío es un hilo fino, rápido, que no se gasta porque lo aprendí a racionar en una vida de racionar. Racionar es un oficio. El oficinista muerto sabe racionar."

    vek "Grr. ¿Por qué no sacas el cuchillo, prestado?"

    ke "Porque el cuchillo es de ella. Yo no uso lo que es de ella."

    show fg eberardo_poseido at left with dissolve
    show fg sera at right with dissolve

    "{i}Lo digo y no sé por qué lo digo. Es verdad y no es verdad. Sera me mira entonces, y me mira con esos ojos que ya no son del todo humanos, y hay un segundo en el que el círculo se llena de un silencio que no es de respeto sino de vergüenza.{/i}"

    "{i}Yo no quiero que me mire. Quiero que me tema. Temer es más limpio.{/i}"

    hide fg sera with dissolve
    show fg eberardo_poseido at center with dissolve

    "{i}Vek carga.{/i}"

    "{i}La pelea no se describe: el ruido es un rugido y un golpe sordo, y después el polvo. Cuando el polvo baja, Vek está de rodillas, con el cuerno partido, y yo estoy de pie, con la mano sangrando, y un hilo de maná verde que sale de su pecho y se enrosca en el mío como una enredadera.{/i}"

    "{i}Los Ojos Demoníacos lo ven todo: el corazón de Vek late fuera de su cuerpo, flotando, un puño de carne que late con luz propia. La tribu entera inclina la cabeza. No aplaude. La inclinación es el aplauso de los que no tienen manos.{/i}"

    gorr "Está bien. La fila se mueve. Vek, agradece."

    "{i}Vek se arrastra con la voz rota.{/i}"

    vek "Gracias."

    ke "No me des las gracias. Ahora te devoro. Es la regla."

    "{i}Y aquí la regla se me atraganta. Devorar no es matar. Matar es limpio: un agujero, un hilo que se corta. Devorar es abrir, es meter la mano, es caliente, es un sabor a hierro y a hierba quemada, es un recuerdo que no es mío que entra por la boca.{/i}"

    "{i}El corazón de Vek sabe a resentimiento y a infancia de barro. Me pasa algo en la garganta: no es asco, es algo peor, que es familiaridad. Lo trago. El hilo verde se me mete por la mano y sube por el brazo. Vek deja de ser. Y yo subo un peldaño en la fila.{/i}"

    $ vn_devoro_demonio = True

    "{i}Una voz suena muy abajo, como desde un pozo; una palabra, nada más.{/i}"

    eb_int "No..."

    ke "Ya lo sé. No. Pero ya está hecho."

    "{i}La voz no vuelve. Nunca vuelve del todo. Solo eso: un eco de sacerdote en un cuerpo que ya no cura nada.{/i}"

    show fg eberardo_poseido at left with dissolve
    show fg sera at right with dissolve

    menu:
        "{i}Qué hacer con el resto del plato.{/i}"

        "Compartir el corazón con Sera.":
            $ vn_compartio_corazon = True
            "{i}Le tiendo la mitad que todavía palpita entre ceniza y vapor. Sera no pregunta. Lo toma con los dedos manchados de hollín y lo acepta sin apartar la vista de la mía.{/i}"
            "{i}El vínculo se estrecha de golpe. A través de los Ojos Demoníacos, un mismo hilo verde se anuda entre su pecho y el mío, latiendo al mismo compás.{/i}"
            hide fg sera with dissolve
            hide fg eberardo_poseido with dissolve
            return "a4_e1_5"

        "Guardarlo para ti (más poder, más soledad).":
            $ vn_compartio_corazon = False
            "{i}Me quedo el resto hasta la última gota de maná. El calor me ensancha las venas y me deja el pecho más grande y más solo.{/i}"
            "{i}Sera lo nota. No dice nada, pero da medio paso atrás y la distancia entre nosotros vuelve a quedar marcada en la ceniza.{/i}"
            hide fg sera with dissolve
            hide fg eberardo_poseido with dissolve
            return "a4_e1_5"

        "Darlo a la tribu, sin probar más (ganar la fila sin el poder).":
            $ vn_compartio_corazon = False
            "{i}Dejo el resto sobre la piedra de Gorr. La tribu inclina otra vez la cabeza con un respeto seco; Gorr sonríe con sus dientes negros, pero mi cuerpo se queda con un hambre sorda en el estómago.{/i}"
            hide fg sera with dissolve
            hide fg eberardo_poseido with dissolve
            return "a4_e1_4"
