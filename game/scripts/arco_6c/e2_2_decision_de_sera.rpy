## Arco 6c — Capítulo 2 — Escena 2.2: La decisión de Sera

label a6c_e2_2:

    $ vn_current_scene = "a6c_e2_2"
    $ save_name = _("Arco 6c · La decisión de Sera")
    scene bg a6c_e2_2 with fade

    "{i}El campamento demoníaco, a tres leguas del paso. Tiendas de piel, hogueras de hueso, el olor a grasa y a hierbas que no crecen en el continente humano. Los esclavos duermen en corrales de piedra.{/i}"

    "{i}Sera camina entre las hogueras, con la espada al hombro, sin mirar a nadie. Un demonio de la tribu Superd, enorme, con la boca llena, levanta la vista y vuelve a su plato.{/i}"

    "{i}No la molesta. En la corte de Rikarisu, la que mata al señor es la señora; la señora es la que no se toca.{/i}"

    show fg sera_demonio at center with dissolve

    sera "{i}(Para sí) Él no me mira con asco. Es lo que me enamoró. No me mira con asco y no me mira con piedad. Me mira como se mira un papel. Y yo me dejé mirar.{/i}"

    sera "{i}Me dejé mirar durante años, que es lo que hago desde que tengo uso de razón: dejarme mirar, dejarme usar, quedarme con lo que sobre. Lo que sobra es poco. Lo que sobra es esta espada y esta mano.{/i}"

    "{i}Pasa junto a un corral. Una niña esclava, de las que vinieron del valle, la mira. No pide nada. Sera se detiene. Le tiende la mano. La niña no la coge.{/i}"

    "Niña" "Eres la del señor."

    sera "Sí."

    "Niña" "¿Vas a matarlo?"

    "{i}Sera no responde. Se queda ahí, con la mano tendida, hasta que la niña se aparta. Después sigue caminando.{/i}"

    sera "No. No voy a matarlo. Voy a matarlo. Lo he decidido hace un rato y no lo he decidido nunca. No por el mundo. El mundo no se arregla: es un trámite que no avanza."

    sera "Lo voy a matar porque el trámite no se acaba, y él es el trámite, y yo soy la que firma el finiquito."

    sera "Porque la paz no la va a firmar un héroe muerto ni una princesa furiosa ni una condesa con números. La paz la firma la que mata al señor. La señora de la maldad. Ese es mi nombre. Ese es mi trámite."

    "{i}Llega a la tienda de la cocina. Un cuchillo de carnicero, de hoja ancha, con mango de hueso. Lo mira. También mira la espada del Grifo, que lleva al hombro. Se lo piensa.{/i}"

    menu:
        "El arma. ¿Qué empuña Sera antes de entrar a la tienda del Señor?"

        "La espada del Grifo":
            $ vn_sera_arma = "espada"
            "{i}Pesa. Pesaba cuando tenía diecinueve años y era una espada de verdad. Ahora pesa de otra manera.{/i}"
            "{i}La deja apoyada en la entrada de la tienda. No va a matar a nadie con su mejor espada. Antes de cruzar el umbral hacia la tienda del Señor, guarda el cuchillo de carnicero en la manga.{/i}"
            hide fg sera_demonio with dissolve
            return "a6c_e2_3"

        "El cuchillo de carnicero":
            $ vn_sera_arma = "cuchillo"
            "{i}Cabe en la manga. No es una espada. No es un símbolo. Es un cuchillo. Los cuchillos son para cocinar y para cortar.{/i}"
            hide fg sera_demonio with dissolve
            return "a6c_e2_3"
