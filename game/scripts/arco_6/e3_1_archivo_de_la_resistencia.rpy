################################################################################
## Escena 3.1 — El archivo de la resistencia

label a6_e3_1:
    $ vn_current_scene = "a6_e3_1"
    $ save_name = _("Arco 6 · El archivo de la resistencia")
    scene bg a6_e3_1 with fade

    "{i}Hay resistencia. Había que esperarlo.{/i}"

    "{i}Hay una condesa exiliada que firma cartas en un barco, hay un sacerdote que predica en un sótano y hay una adolescente de diecinueve años con la cara hinchada de un mal sueño y con un cuchillo de caza que no se le olvida.{/i}"

    show fg kazuki_en_vorgath at center with dissolve

    kn "Elena. Diecinueve. Tres años y medio desde aquella madrugada. Cuenta los días, seguro. La gente que se escapa cuenta los días: es lo único que le queda barato."

    "{i}Un informe sobre la mesa: una cabeza de lobo demoníaco muerta en el bosque de Liria, con un cuchillo clavado en el ojo izquierdo.{/i}"

    "{i}Técnica de cazador de Liria. Técnica de Eberardo, que aprendió a matar liebres de niño.{/i}"

    kn "Me enseñó el cuerpo. Me enseñó a curar y me enseñó a matar liebres. Las dos cosas salieron del mismo brazo. Interesante lo de las dos cosas."

    hide fg kazuki_en_vorgath with dissolve

    return
