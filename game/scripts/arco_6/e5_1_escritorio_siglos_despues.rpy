################################################################################
## Escena 5.1 — El escritorio, siglos después

label a6_e5_1:
    $ vn_current_scene = "a6_e5_1"
    $ save_name = _("Arco 6 · El escritorio, siglos después")
    scene bg a6_e5_1 with fade

    "{i}El escritorio, siglos después.{/i}"

    "{i}El imperio funciona. Eso es lo terrible: funciona. Hay turnos de río y de puente. Hay cupo de grano. Hay cola.{/i}"

    "{i}Hay una revuelta que sigue en la cola desde hace trescientos años y que ya nadie recuerda para qué estaba y sin embargo sigue en la cola.{/i}"

    show fg kazuki_en_vorgath at center with dissolve

    kn "Funciona. Yo quería que funcionase y funciona y funciona y no se acaba de funcionar nunca..."

    kn "...como aquella fila del banco, como aquel certificado de defunción, como aquella compra de huevos que ya no quedaban."

    "{i}Un secretario joven trae el papel de la semana.{/i}"

    "Secretario" "Señor. El cupo del norte. Tres cosas."

    kn "Tres cosas. Siempre tres."

    "Secretario" "¿Señor?"

    kv "Nada. Diga."

    hide fg kazuki_en_vorgath with dissolve

    return
