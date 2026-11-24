## Arco 2 · Escena 2.1 — La puerta de Ashwick, mediodía

label a2_e2_1:
    $ vn_current_scene = "a2_e2_1"
    $ save_name = _("Arco 2 · La puerta de Ashwick, mediodía")
    scene black with fade
    centered "{size=34}{b}Capítulo 2 — Ashwick{/b}{/size}"
    scene bg a2_e2_1 with fade

    "{i}Una muralla de adobe y piedra robada. Guardias con la librea de ningún reino. El ruido del mercado antes de verlo: voces, un martillo, un látigo que no se ve.{/i}"
    show fg eberardo_poseido at center with dissolve
    kn "Ashwick no tiene un rey."
    kn "Tiene un consejo de mercaderes, trescientos guardias asalariados y un lema que no está escrito en ningún sitio pero que se nota en el aire: {i}todo se vende, todo se compra, y lo que no se vende es porque aún no se le ha puesto precio{/i}."
    kn "La puerta es un arco de adobe con una cadena de hierro colgando como un adorno, y los guardias no preguntan nombres, preguntan moneda."
    kn "Yo bajo la capucha y suelto una moneda de la alforja, una de las de Eberardo, de las que olían a cera y a incienso. El guardia la mira, la muerde, me mira a mí, me ve un sacerdote con la ropa de viaje y las manos limpias, y me deja pasar."
    kn "Los sacerdotes no son sospechosos. Los sacerdotes son clientes."
    kn "Dentro, el olor."
    kn "El olor es lo primero, como en todas partes, pero aquí el olor es un mercado entero: pescado del puerto, alquitrán de los barcos, pimienta y clavo de las especias, estiércol de caballo, cerveza derramada, hierba de los establos, y por debajo de todo, un hilo dulzón, un hilo que no es de cocina."
    kn "Sudor. Mucha gente junta, muchos miedos, muchos cuerpos que no se han lavado. El hilo dulzón es el sudor de los que están atados."
    kn "Nota para el cuerpo: no pienses. Nota para el alma: no sientas. Nota para los dos: esto es una oficina, y la oficina huele así."

    return "a2_e2_2"
