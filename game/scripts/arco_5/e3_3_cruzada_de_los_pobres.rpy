################################################################################
## Escena 3.3 — La cruzada de los pobres

label a5_e3_3:
    $ vn_current_scene = "a5_e3_3"
    $ save_name = _("Arco 5 · La cruzada de los pobres")
    scene bg a5_e3_3 with fade

    "{i}Lo que la Coalición no controla es el pueblo. El pueblo, que no firma concordatos, se levanta solo, con horcas, con hoces, con una fe que le sale por las orejas.{/i}"

    "{i}En los caminos del sur, columnas de aldeanos con cruces de madera van hacia la frontera. No saben luchar. Vienen igual.{/i}"

    "{i}En un camino, con una hoz al hombro, un aldeano viejo le habla a un joven.{/i}"

    "Aldeano viejo" "Yo no vine a pelear. Vine a que no se diga que no vine."

    kn "Anoto: esta frase es la mejor frase del siglo. Anoto: me la voy a robar. Anoto: ya me la robé."

    menu:
        "La primera presa de la guerra. ¿Qué hacer frente a la Coalición y la cruzada?"

        "Esperar al invierno":
            "{i}Ahorras tropas y pierdes la iniciativa. Mientras esperas, la Coalición termina de organizarse.{/i}"
            return "a5_e4_1"

        "Atacar Ashwick ahora":
            "{i}Tomas la ciudad fronteriza y te haces con el gremio y los graneros antes de que el cerco se cierre.{/i}"
            return "a5_e4_1"

        "Dejar pasar la cruzada":
            "{i}Los aldeanos mueren solos en el desierto del norte y la Iglesia pierde la cara ante sus propios fieles.{/i}"
            return "a5_e4_1"
