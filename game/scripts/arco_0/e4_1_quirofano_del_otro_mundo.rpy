################################################################################
## Escena 4.1 — El quirófano del otro mundo

label a0_e4_1:
    $ vn_current_scene = "a0_e4_1"
    $ save_name = _("Arco 0 · El quirófano del otro mundo")
    scene bg a0_e4_1 with fade

    "{i}Y entonces los sonidos se ordenan. Se oye una campana lejana, no la campana del altar, otra campana, una campana de iglesia, pero más profunda, más honda, y se oye un murmullo, una lengua que no conozco, una lengua de vocales largas y consonantes suaves, como agua.{/i}"

    "{i}Unas manos que me tocan, que me levantan, que me ponen en una camilla, y una luz, una luz fría y azul que me atraviesa los párpados, y una voz, una voz de mujer, vieja, cansada, que dice algo que no entiendo.{/i}"

    "{i}Y otra voz, una voz de hombre, joven, que dice mi nombre, pero no es mi nombre, no es mi nombre, es otro nombre, un nombre que no conozco, un nombre que me suena a lluvia, a campo, a incienso, a casa.{/i}"

    "{i}Esa voz dice: \"Despierta\", y dice: \"Eberardo\", y dice: \"aguanta\", y dice: \"no te vayas\", y el latido que no es mío se acelera, y el frío se vuelve calor, y el calor se vuelve sangre, y la sangre me sube por el cuello, por la cara, por los ojos.{/i}"

    "{i}Abro los ojos, y no veo la sala, no veo el techo, no veo la soga: veo un techo de piedra, veo una lámpara de aceite, veo una ventana con un cielo que no es el cielo de Tokio.{/i}"

    "{i}Veo unas manos que no son las mías, unas manos grandes, morenas, con un anillo de bronce, con las uñas sucias, con una herida en el dorso.{/i}"

    "{i}Y esas manos me tocan el pecho, y las siento, las siento de verdad, las siento como si fueran mías, y son mías, y no son mías, y no son mías, y no son mías.{/i}"

    "Voz de mujer" "Ya respira. Ya respira."

    show fg anselmo at right with dissolve

    "{i}Una voz de hombre, cerca, urgente, con una lágrima contenida.{/i}"

    anselmo "Eberardo. Soy yo. Soy el padre Anselmo. No te vayas. Quédate. Quédate."

    "{i}Yo no soy Eberardo. Yo soy Kazuki. Yo soy un oficinista de veintisiete años que acaba de morir en una horca, en Tokio, en el siglo veintiuno.{/i}"

    "{i}Y sin embargo estoy aquí. Y sin embargo respiro. Y sin embargo este cuerpo, este pecho, estas manos, esta voz que sube por la garganta y que no es la mía, me obedecen.{/i}"

    "{i}Me siento levantar. Me siento incorporar. Me siento mirar hacia abajo, hacia un cuerpo vestido con una túnica raída, con un pecho de hombre de cuarenta años, con un vientre que respira, con un corazón que golpea.{/i}"

    "{i}El corazón golpea, y golpea, y golpea, y yo cuento los golpes, uno, dos, tres, y cuento, y cuento, y no me detengo, porque es lo único que sé hacer, contar, contar, contar, y en ese contar, una cosa se me queda: el nombre que me han dado. Eberardo.{/i}"

    "{i}Y otra cosa, más abajo, en un rincón oscuro, una cosa que se ríe por lo bajo, una cosa que ya estaba aquí antes, una cosa que conoce esta piel, que la conoce mejor que yo.{/i}"

    "{i}Y que susurra, con la voz de un sacerdote cansado, con la voz de un hombre bueno, con la voz de un muerto que no se ha ido del todo.{/i}"

    "{i}En el interior, una palabra, una sola palabra, dicha con la voz de quien reza.{/i}"

    eb_int "No.{#eb_int}"

    "{i}Y yo abro la boca, y la boca dice lo que yo quiero que diga, y la voz que sale es la de un hombre de cuarenta años, ronca, rota.{/i}"

    ke "¿Dónde estoy?"

    "{i}Todo se congela. La lámpara de aceite tiembla. El padre Anselmo se lleva las manos a la cara. La vieja se santigua.{/i}"

    show fg eberardo at left with dissolve

    "{i}Y en un rincón de la habitación, que antes no estaba, hay un espejo, un espejo de bronce, empañado, y el espejo me mira, y yo me miro, y la cara que me devuelve no es la mía.{/i}"

    "{i}Una sola línea, cortada, como una trampa que se abre.{/i}"

    ke "No. No soy yo."

    hide fg anselmo with dissolve
    hide fg eberardo with dissolve
    scene black with fade

    "{i}Negro. Silencio. Un latido. El latido que no es el mío.{/i}"

    $ vn_cuerpo = "eberardo"
    $ vn_voz = "kazuki"
    $ vn_ruta = "oscura"
    $ vn_humanos = "en_guerra"
    $ vn_bruja = "viva"

    return "arco_1"
