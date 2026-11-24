################################################################################
## Escena 4.6 — La corte, después

label a6b_e4_6:
    $ vn_current_scene = "a6b_e4_6"
    $ save_name = _("Arco 6b · La corte, después")
    scene bg a6b_e4_6 with fade

    "{i}El castillo se vacía. Los esclavos bajan por las escaleras, descalzos, en silencio, mirando la luz del mediodía como si no la hubieran visto en años. Borek los guía. Romelia cuenta, con el libro, con la mano que tiembla.{/i}"

    "{i}Aya entra con los suyos. Busca entre los esclavos. Busca a Nilo. No lo encuentra. Pregunta a un anciano, que señala la pila de madera, detrás de la mina.{/i}"

    "{i}Aya va. No grita. Se sienta junto a la pila. Allí hay un caballo de madera, el mismo que ella dejó en la puerta de su casa, que alguien trajo hasta aquí, que alguien puso junto a los tablones. No se sabe por qué. No se pregunta. Lo coge.{/i}"

    show fg ren at center with dissolve

    "{i}Ren sale del castillo. Se queda en el borde del cráter, mirando el valle: las aldeas, los campos, el humo que sube, el cielo rojo que se va lavando. Liora está a su lado, con el hombro vendado.{/i}"

    liora "{i}(bajo){/i} ¿Cuántos?"

    ren "No lo sé. No quiero saberlo."

    liora "Eso no es una respuesta."

    ren "Es la única que tengo."

    "{i}Se quedan. Abajo, Romelia cierra el libro. Aya siembra. Kaede está enterrada en el bosque, junto a Veyra, con una losa de madera y su nombre.{/i}"

    "{i}Sera está enterrada al lado, con otra losa, sin nombre: nadie sabe qué nombre ponerle. La Iglesia quiere quemarla; Liora lo impide.{/i}"

    liora "¿Por qué la entierras junto a Kaede?"

    ren "{i}(con la voz pequeña){/i} Porque alguien tuvo que quererla."

    liora "{i}(asintiendo){/i} Esa es la respuesta que me temía."

    hide fg ren with dissolve

    "{i}El héroe no salvó a todos. Salvó a los que quedaban.{/i}"

    "{i}La diferencia es lo que tuvo que pagar: dos lápidas con nombre, una sin nombre, una aldea vacía, un hombre que cuenta, una niña con un pan duro, un reloj apagado, una espada que no se suelta.{/i}"

    return
