label a4_e3_1:
    $ vn_current_scene = "a4_e3_1"
    $ save_name = _("Arco 4 · El salón sin techo")
    scene bg a4_e3_1 with fade

    "{i}Capítulo 3 — Vorgath.{/i}"

    "{i}El salón del trono de Vorgath no tiene techo: está excavado en la roca y se abre al agujero del cráter, y por el agujero se ve un trozo de cielo que cambia de color sin razón. El trono es de hueso de algo enorme. Vorgath no está sentado: está de pie, mirando arriba.{/i}"

    "{i}Vorgath mide tres metros. Tiene la piel del color de las brasas apagadas, seis dedos en cada mano, y una voz que suena a catedral. Lo primero que sorprende no es el tamaño: es la educación.{/i}"

    show fg eberardo_poseido at left with dissolve
    show fg vorgath at right with dissolve

    "{i}Vorgath habla sin volverse.{/i}"

    vorgath "Padre de Liria. El del cuerpo prestado. Pase, pase. Discúlpeme el techo: a mí me gusta ver el cielo y a los que vienen a verme les gusta que yo mire el cielo, que es una forma de decirles que no les tengo miedo."

    kn "Anoto: habla como un notario. Anoto: los monstruos más grandes siempre hablan como notarios. Anoto: me gusta."

    ke "Señor Vorgath."

    "{i}Se da la vuelta con una sonrisa de dientes demasiado parejos.{/i}"

    vorgath "Señor. Qué palabra tan pequeña para lo que soy y qué palabra tan grande para lo que usted viene a pedirme. Diga. Tengo la tarde entera. La tarde entera y otras quinientas."

    hide fg vorgath with dissolve
    hide fg eberardo_poseido with dissolve

    return "a4_e3_2"
