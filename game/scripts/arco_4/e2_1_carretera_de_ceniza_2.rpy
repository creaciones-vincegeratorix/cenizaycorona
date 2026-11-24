label a4_e2_1:
    $ vn_current_scene = "a4_e2_1"
    $ save_name = _("Arco 4 · La carretera de ceniza")
    scene bg a4_e2_1 with fade

    "{i}Capítulo 2 — El cráter.{/i}"

    "{i}La carretera a Rikarisu no es una carretera: es una cicatriz. Ceniza compactada por millones de pasos, negra y brillante como el lomo de un pez muerto.{/i}"

    "{i}A los lados, postes de hueso con calaveras que no son de humanos ni de demonios: son de otra cosa, de algo que este mundo se olvidó de nombrar.{/i}"

    show fg eberardo_poseido at left with dissolve

    ke "En el mundo anterior había una autopista entre Tokio y Yokohama. Iba en autobús los viernes y miraba por la ventanilla y contaba camiones."

    ke "Aquí no hay camiones. Hay caravanas de demonios cargando sal, maná seco y cosas que no quiero saber qué son. Contar me sigue calmando."

    ke "Anoto: llevo tres días contando caravanas. Anoto: cuarenta y una. Anoto: la fila sigue sin avanzar."

    show fg sera at right with dissolve

    "{i}Sera camina a su lado desde hace un mes entero. Sera no habla mucho. Sera mira el horizonte como quien espera a alguien que ya no vendrá.{/i}"

    sera "Mañana llegamos."

    ke "¿Lo has visto?"

    sera "He visto el resplandor. De noche el cráter se ve desde dos días de camino. Es como una herida que no cierra."

    kn "Una herida que no cierra. Bonito. Ella describe un volcán como una herida y yo describo un imperio como una oficina. Entre los dos no hacemos un poeta entero, pero hacemos algo."

    hide fg sera with dissolve
    hide fg eberardo_poseido with dissolve

    return "a4_e2_2"
