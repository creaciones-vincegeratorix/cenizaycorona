## Arco 2 · Escena 3.5 — Corvin, Opción B

label a2_e3_5:
    $ vn_current_scene = "a2_e3_5"
    $ save_name = _("Arco 2 · Corvin, Opción B")
    scene bg a2_e3_5 with fade

    "{i}El patio de Corvin. La caravana, con los toldos bajos. Tres esclavos atados a una viga. Un gato en una caja.{/i}"
    show fg eberardo_poseido at left with dissolve
    corvin "Decidiste rápido. Me gusta. Los que deciden rápido o son tontos o son culpables, y los dos me sirven. La caravana sale en cuatro días, no en seis."
    corvin "Hay novedades: la ruta del sur está caliente, hay monstruos C merodeando el camino de las salinas, y un barco de Puerto Ceniza que zarpa con la luna nueva. Te necesito entero, no magullado."
    corvin "¿Puedes curar a un hombre que ha visto algo que no debe?"
    ke "Eso es lo que quiero ver."
    "{i}(sonriendo, sin dientes de oro, con todos los suyos){/i}"
    corvin "Entonces estamos en el mismo negocio: los dos vendemos lo que no se debe ver."

    $ vn_trato_corvin = True
    return "a2_e3_7"
