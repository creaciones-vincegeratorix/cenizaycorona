## Arco 2 · Escena 4.3 — Opción A: la escapada

label a2_e4_3:
    $ vn_current_scene = "a2_e4_3"
    $ save_name = _("Arco 2 · Opción A: la escapada")
    scene bg a2_e4_3 with fade

    "{i}La caravana, con los toldos levantados. Corvin, con un látigo sin usar. Los esclavos atados. La ciudad ardiendo en el humo.{/i}"
    show fg eberardo_poseido at left with dissolve
    corvin "¡Sube! ¡Sube, que el gremio nos va a cobrar la calle si nos quedamos!"
    kn "La ciudad arde un poco, la suficiente. El garm está en el mercado y el gremio está en el mercado y las puertas están casi vacías de guardias, porque los guardias son del mercado."
    kn "Corvin sube al carro de delante, los esclavos suben al de atrás, y yo subo al medio, el de la carga que no se declara, y la caravana sale al trote por la puerta del este, hacia las salinas, hacia el sur, hacia Puerto Ceniza, mientras atrás el garm rompe algo que suena a campana."
    kn "No miro atrás. Mirar atrás es de los que se arrepienten. Yo no me arrepiento. Yo hago cuentas: una ciudad menos, un monstruo menos, un barco más cerca."
    kn "En el carro, la carga que no se declara se mueve. No es tela. No es sal. Corvin no dice. Yo no pregunto. En Ashwick, lo que no se declara es lo único que vale."

    return "a2_e4_5"
