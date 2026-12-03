label a7_e1_4:
    $ vn_current_scene = "a7_e1_4"
    $ save_name = _("Final Malo 1 · Plaza de Liria")
    scene bg a7_e1_4 with fade

    "{i}El cadalso de feria. Lo que se usa dos veces al año para el teatro de la cosecha. La aldea entera, aunque nadie quiera mirar.{/i}"

    "{i}La horca no es de horca: es la espada del alguacil del valle, que viene de Ashwick y cobra por cabeza.{/i}"

    show fg eberardo_poseido at center with dissolve

    "Alguacil" "{i}(Aburrido){/i} ¿Alguna última?"

    ke "Sí. Que me den un certificado."

    "Alguacil" "¿Qué?"

    ke "Nada."

    hide fg eberardo_poseido with dissolve
    scene black with fade

    "{i}La espada no es limpia. La plaza no es bonita. El cielo de Liria es el mismo que curó cien manos y hoy no cura ninguna.{/i}"

    scene bg a7_e1_4 with fade
    show fg elena at center with dissolve

    "{i}En el borde del gentío, contra la cerca, una adolescente de dieciséis años con la cara hinchada de llorar y las manos con vendas se queda de pie hasta el final, sin desviar la mirada, para poder contarlo después.{/i}"

    hide fg elena with dissolve
    scene black with fade

    show fg elena_adulta at center with dissolve

    elena "{i}(Años después, en un mesón de Ashwick, con una jarra delante y la voz plana){/i} Yo lo vi. No me fui antes de tiempo. Se lo digo porque después hay gente que dice que uno se va antes de tiempo para no aguantar."

    elena "Yo lo vi todo, padre. Usted me enseñó a no cerrar los ojos en la iglesia cuando había que rezar. Me sirvió."

    hide fg elena_adulta with dissolve

    "{i}Elena se levanta, deja la jarra sin tocar y se va. El mesón sigue. Nadie aplaude. Nadie aplaude nunca en este mundo.{/i}"

    $ vn_cuerpo = "muerto"
    $ vn_voz = "kazuki"
    $ vn_bruja = "viva"
    $ vn_humanos = "en_guerra"
    $ vn_final_alcanzado = _("Final Malo 1 — La casa que no se abre")

    return "fin_historia"
