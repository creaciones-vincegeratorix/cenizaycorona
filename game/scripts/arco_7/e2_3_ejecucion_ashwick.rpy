label a7_e2_3:
    $ vn_current_scene = "a7_e2_3"
    $ save_name = _("Final Malo 2 · Ejecución en Ashwick")
    scene bg a7_e2_3 with fade

    "{i}El cadalso nuevo de piedra, que Ashwick tiene porque Ashwick cobra peaje. El verdugo lleva máscara por decoro, no por miedo.{/i}"

    show fg eberardo_poseido at center with dissolve

    "Verdugo" "{i}(Mecánico){/i} Arrodíllese."

    kn "Arrodillarse. Otro trámite."

    "{i}Se arrodilla. El cuerpo de Eberardo persigna sin permiso y esta vez Kazuki lo deja, porque ya no importa, porque la mano del sacerdote ya no le pertenece a nadie.{/i}"

    "{i}En la primera fila, una mujer con mantilla de luto. Es la esposa de un aldeano de Liria que no vino, porque prefirió quedarse con los que quedan.{/i}"

    "{i}Mira sin odio. Mira como se mira a un animal que se murió en el camino: con lástima y con asco a la vez y las dos cosas juntas en la misma cara.{/i}"

    kn "Es bonito, de un modo torcido, que una plaza entera te mire. Uno pasa la vida entera sin que nadie lo mire."

    kn "Yo pasé veintisiete años en Tokio, en una oficina de Shinjuku, sin que nadie me mirase y ahora me miran ochocientas personas de una vez y es la última vez."

    hide fg eberardo_poseido with dissolve
    scene black with fade

    "{i}El golpe. La plaza aplaude un segundo y luego se da cuenta de que no hay nada que aplaudir y el aplauso se muere igual de rápido que nació.{/i}"

    $ vn_cuerpo = "muerto"
    $ vn_voz = "kazuki"
    $ vn_bruja = "viva"
    $ vn_humanos = "en_guerra"
    $ vn_final_alcanzado = _("Final Malo 2 — La jaula de Ashwick")

    return "fin_historia"
