## Arco 6c — Capítulo 1 — Escena 1.5: Rikarisu, la noticia

label a6c_e1_5:

    $ vn_current_scene = "a6c_e1_5"
    $ save_name = _("Arco 6c · Rikarisu, la noticia")
    scene bg a6c_e1_5 with fade

    "{i}El trono. Kazuki está de pie, mirando el mapa. Un mensajero demonio, pequeño, de la tribu Migurd, espera de rodillas con una bandeja de bronce.{/i}"

    "{i}En la bandeja, un papel y una pluma blanca: el héroe, muerto. La pluma blanca es el anuncio de muerte en la corte de Rikarisu. Kazuki no la toma.{/i}"

    show fg kazuki_en_vorgath at center with dissolve

    kv "No hace falta que la leas. Ya lo sé."

    "Mensajero" "Mi señor, el héroe ha muerto. El ejército se retira."

    kv "Nota: el héroe ha muerto a las doce y cuarto. Nota: la princesa no ha llorado. Nota: la capitana ha dado la orden de retirada."

    kv "Nota: la Coalición ha perdido cuatrocientos doce efectivos y la esperanza. Nota: la esperanza no se pesa, pero pesa."

    "Mensajero" "¿Qué hacemos, mi señor?"

    kv "Avanzar. Que la primera línea ocupe el paso. Que la segunda línea ocupe las aldeas del valle. Que la tercera línea se quede donde está."

    kv "Nota: no los aniquiles. Nota: una muchedumbre con miedo pide la paz. Nota: la paz es el siguiente trámite."

    "{i}El mensajero se va, arrastrándose. Sera entra por el lateral, con la espada al hombro. Ha oído todo.{/i}"

    show fg kazuki_en_vorgath at left with dissolve
    show fg sera_demonio at right with dissolve

    sera "¿Ya?"

    kv "Ya."

    sera "¿Y ahora qué?"

    kv "Ahora el trámite."

    sera "{i}(Quedamente){/i} ¿Y después del trámite?"

    kv "Hay otro trámite. Siempre hay otro trámite. Esa es la única cosa que he aprendido en este mundo: el trámite no se acaba. Se firma, y hay otro."

    "{i}Sera se queda mirando el mapa. Su mano, sobre el pomo de la espada, se levanta un poco y vuelve a caer.{/i}"

    sera "Entiendo."

    kv "No entiendes nada. Pero está bien que lo digas."

    hide fg kazuki_en_vorgath with dissolve
    hide fg sera_demonio with dissolve

    return
