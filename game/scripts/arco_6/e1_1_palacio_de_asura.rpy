################################################################################
## Escena 1.1 — Palacio de Asura, salón del trono, tres meses después

label a6_e1_1:
    $ vn_current_scene = "a6_e1_1"
    $ save_name = _("Arco 6 · Palacio de Asura, salón del trono")
    scene bg a6_e1_1 with fade

    "{i}Palacio de Asura, salón del trono, tres meses después.{/i}"

    "{i}Las vidrieras del salón del trono tienen agujeros de flecha y hay un olor a incienso que nadie ha pedido.{/i}"

    "{i}El trono es de oro viejo y de madera de roble del Dragón Rojo, y pesa setenta kilos, que es una cifra que Kazuki pidió que le dijeran porque las cifras le dan una tranquilidad que las personas no.{/i}"

    show fg kazuki_en_vorgath at center with dissolve

    kn "Setenta kilos. Un mueble. Al final todo baja a muebles y a facturas."

    "{i}La corte está llena de demonios y de humanos arrodillados y de los dos a la vez, que es lo más interesante: ya no se distinguen de lejos.{/i}"

    "{i}Los humanos llevan la marca del Pacto de Sangre en la muñeca izquierda, un tatuaje rojo que no duele, que solo avisa.{/i}"

    "Chamberlán" "{i}(leyendo, con voz de oficina){/i} Por la gracia del cráter y por el hambre que sube y baja, se corona a Kazuki, llamado Vorgath, llamado el Padre, llamado la Ceniza..."

    "Chamberlán" "...señor de los cinco continentes del sur y del norte, dueño de las tres rutas del mar, guardián de las horcas y de los graneros."

    kn "Tres títulos y un apodo. Los apodos son lo único que se gana sin trámite."

    show fg kazuki_en_vorgath at left with dissolve
    show fg sera_demonio at right with dissolve

    "{i}Sera está de pie a su derecha, con una corona más pequeña y una espada que ya no se usa. Sera mira la sala con la cara de quien ha ganado algo que no pedía.{/i}"

    sera "{i}(bajito, sin mirarlo){/i} Me duele la espalda."

    kv "{i}(bajito){/i} Ya te la curan."

    sera "No me la cure. Que me duela. Así sé que es verdad."

    "{i}La corona se la pone él mismo. Es un detalle que la corte comenta después: nadie se la quita y nadie se la pone.{/i}"

    "{i}Y eso, en la historia de Asura, solo lo hizo un rey que terminó mal y otro que terminó peor.{/i}"

    hide fg sera_demonio with dissolve
    hide fg kazuki_en_vorgath with dissolve

    return
