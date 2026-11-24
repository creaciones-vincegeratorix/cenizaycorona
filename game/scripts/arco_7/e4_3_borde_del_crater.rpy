label a7_e4_3:
    $ vn_current_scene = "a7_e4_3"
    $ save_name = _("Final Malo 4 · El borde del cráter")
    scene bg a7_e4_3 with fade

    "{i}Los dejan en el borde para que el viento termine el trabajo. Es una costumbre de Rikarisu: el cráter se come a los que sobran y no hace falta firmar nada.{/i}"

    show fg vorgath at right with dissolve

    vorgath "{i}(Desde arriba, casi con ternura){/i} Verá, padre. Yo también fui un buen hombre. Los buenos hombres duramos más. Por eso duramos."

    hide fg vorgath with dissolve
    show fg sera at center with dissolve

    "{i}Sera se arrastra hasta él. Se toman de la mano. Ella le dice bajito que lo siente, que lo siente mucho, que lo siente desde que nació y que ahora le toca a él y que perdón.{/i}"

    kn "Perdón. La primera palabra buena de este mundo y viene de una boca rota."

    hide fg sera with dissolve
    scene black with fade

    "{i}Caen juntos. El cráter no hace ruido cuando se come a dos personas. Ese es el detalle que más asusta: que el cráter no hace ruido.{/i}"

    $ vn_cuerpo = "muerto"
    $ vn_voz = "kazuki"
    $ vn_bruja = "viva"
    $ vn_humanos = "en_guerra"
    $ vn_final_alcanzado = _("Final Malo 4 — El cráter los mira")

    return "fin_historia"
