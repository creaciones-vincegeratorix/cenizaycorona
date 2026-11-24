## Arco 1 — Capítulo 1, Escena 1.4: El cura que cura

label a1_e1_4:
    $ vn_current_scene = "a1_e1_4"
    $ save_name = _("Arco 1 · El cura que cura")
    scene bg a1_e1_4 with fade

    show fg eberardo at center with dissolve

    "{i}El cuerpo se arrodilla junto al tratante. La boca reza en una lengua que no es la mía; las manos se colocan; la luz sale otra vez, pero esta vez no es blanca: es blanca por dentro y negra por el borde, como una moneda falsa.{/i}"

    "{i}La herida se cierra. El tratante respira. El tratante mira la pierna y después mira al sacerdote, y en su cara hay un resto que no es de gratitud.{/i}"

    "El tratante" "...Padre. La pierna está fría."

    kn "La costura que ha dejado el cuerpo es una línea negra, de un palmo, que le sube por la pantorrilla. El tratante no se queja; la gente del campo no se queja de lo que un cura le deja en la piel."

    kn "Se levanta, se monta, se va. A lo lejos, su espalda se vuelve un punto. Anoto: la curación deja marca. Anoto: la marca es negra. Anoto: el cuerpo no cura; remienda con hilo sucio."

    eb_int "No toques."

    kn "Dos palabras. Una orden y un nombre. No toques a quién. No toques nada. No toques a los niños. La voz lo dice en un susurro que no sé si he oído o si me lo he inventado."

    kn "Da igual. Anoto: el inquilino tiene miedo. Los trámites se aceleran cuando el anterior tiene miedo."

    hide fg eberardo with dissolve
    return "a1_e2_1"
