## Arco 2 · Escena 2.5 — Corvin, Opción B

label a2_e2_5:
    $ vn_current_scene = "a2_e2_5"
    $ save_name = _("Arco 2 · Corvin, Opción B")
    scene bg a2_e2_5 with fade

    "{i}Un patio trasero con barriles. Un hombre delgado, limpio, con un libro de cuentas. Gatos.{/i}"
    show fg eberardo_poseido at left with dissolve
    corvin "Un sacerdote que viaja. Un sacerdote que cura. Un sacerdote que no pregunta. Ya tengo el trío, y el trío es un negocio. Me llamo Corvin. Tengo una caravana que sale al sur, a Puerto Ceniza, en seis días."
    corvin "Llevo telas, sal, tres esclavos de confianza y una carga que no se declara. Necesito un sanador, porque el camino muerde y los que muerden no llegan a puerto. Te doy paso, techo en la caravana, comida, y veinte coronas al llegar."
    corvin "A cambio, curas a los míos y no miras la carga que no se declara. ¿Trato?"
    ke "¿Y si la carga que no se declara muerde?"
    "{i}(sonriendo){/i}"
    corvin "Entonces te vas a reír mucho o a rezar mucho, dependiendo de lo que le funcione mejor a tu Dios."
    ke "Mi Dios está ocupado."
    corvin "Entonces haremos buenas migas."

    $ vn_trato_corvin = True
    return "a2_e2_7"
