################################################################################
## Escena 3.1 — El campamento de la Condesa, frontera del valle, al alba

label a6b_e3_1:
    $ vn_current_scene = "a6b_e3_1"
    $ save_name = _("Arco 6b · El campamento de la Condesa")
    scene bg a6b_e3_1 with fade

    "{i}Carretas. Mulas. Harina. Vino aguado. Vendas. Una mesa bajo una lona, con libros de cuentas y un farol.{/i}"

    show fg romelia at left with dissolve

    "{i}La Condesa Romelia: cuarenta años, el pelo recogido, las manos con tinta, los ojos de quien no duerme desde hace un año.{/i}"

    show fg ren at right with dissolve

    romelia "{i}(sin levantar la vista){/i} ¿Tú eres el héroe?"

    ren "Me han dicho que sí."

    romelia "No me importa lo que te hayan dicho. Me importa lo que comes, lo que pesas y si te vas a desmayar a los tres días."

    romelia "Si te desmayas, te subo a un carro y sigues. No te mando a casa. No hay casa."

    ren "{i}(con una sonrisa torpe){/i} Comemos lo mismo."

    romelia "{i}(levantando la vista, con una sonrisa que no es una sonrisa){/i} Eso es lo que me temía."

    "{i}Le tiende un papel: una lista de pueblos, con números al lado.{/i}"

    romelia "Tarem: trescientas cuarenta almas, esclavizadas hace dos meses. Puente de Ceniza: doscientas diez, llevados al cráter. Villarajo: ciento ochenta, muertos, no sé cuándo."

    romelia "La Granja del Viento: noventa, desaparecidos. Cada número es una carreta que no vuelve. Cada carreta son seis hombres. Cada hombre son dos ojos que no cierran."

    ren "¿Cuántos son en total?"

    romelia "No te voy a decir. Porque vas a intentar salvarlos a todos. Y no se puede. Lo que puedes hacer es elegir la carreta que no se queda."

    ren "{i}(mirando la lista){/i} ¿Y si no quiero elegir?"

    romelia "Entonces vas a hacer lo que hacen todos: elegir sin saber que eliges. Y después vas a contar los muertos y vas a decir que no sabías."

    romelia "Nadie sabe. Eso es lo peor de esta guerra: nadie sabe, y todos firman."

    "{i}Le da un libro de cuentas.{/i}"

    romelia "Lleva esto. Cada pueblo que libres, anota cuántos quedan. No los que salvaste: los que quedan. La diferencia es lo que vas a pagar tú."

    "{i}Ren coge el libro. Pesa más de lo que esperaba.{/i}"

    hide fg romelia with dissolve
    hide fg ren with dissolve

    return
