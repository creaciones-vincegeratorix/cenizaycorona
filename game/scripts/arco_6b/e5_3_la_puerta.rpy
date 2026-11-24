################################################################################
## Escena 5.3 — La puerta, Millishion, al alba

label a6b_e5_3:
    $ vn_current_scene = "a6b_e5_3"
    $ save_name = _("Arco 6b · La puerta")
    scene bg a6b_e5_3 with fade

    "{i}El círculo de la Catedral, el mismo de la convocación, ahora limpio, con flores. Los sabios lo abren de nuevo, al revés: para devolver.{/i}"

    show fg ren at center with dissolve

    "{i}La luz sube. El aire huele a ozono y a papel quemado. Ren está delante, con la mochila, el libro sin cubierta, el reloj apagado.{/i}"

    "Sabia nueva" "{i}(la que ocupa el puesto de Veyra){/i} La puerta se abre una vez. Si entras, vuelves a tu mundo. Si no, te quedas. No hay tercera opción."

    ren "{i}(con la voz rota){/i} ¿Y si no recuerdo mi mundo?"

    "Sabia nueva" "{i}(sin piedad){/i} Entonces no tienes nada que perder. Entra o quédate."

    liora "{i}(detrás de él, con la voz baja){/i} Si te vas, te recordaremos como un niño que vino y se fue. Si te quedas, te recordaremos como un niño que vino y se quedó. Las dos cosas pesan."

    ren "¿Y tú qué quieres?"

    liora "Yo quiero que no me hagan esa pregunta. Yo quiero que la gente siga viva. Eso no es un consuelo: es un hecho. Los hechos no valen la pena. Solo valen."

    ren "{i}(con una sonrisa pequeña){/i} Ya me lo has dicho."

    liora "Porque no lo has entendido."

    menu:
        "{i}La puerta está abierta. Solo se abre una vez.{/i}"

        "Volver a su mundo":
            $ vn_ren_epilogo = "volver"
            "{i}Ren da un paso hacia la columna blanca del círculo. El aire huele a ozono y a papel quemado. No mira atrás.{/i}"
            hide fg ren with dissolve
            return "a6b_e5_4"

        "Quedarse":
            $ vn_ren_epilogo = "quedarse"
            "{i}Ren da un paso atrás. La luz blanca parpadea y se apaga despacio, dejando solo la piedra fría y las flores del suelo.{/i}"
            hide fg ren with dissolve
            return "a6b_e5_4"
