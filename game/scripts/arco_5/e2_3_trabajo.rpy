################################################################################
## Escena 2.3 — Las consecuencias: trabajo

label a5_e2_3:
    $ vn_current_scene = "a5_e2_3"
    $ save_name = _("Arco 5 · Torrava: trabajo")
    scene bg a5_e2_3 with fade

    "{i}El sol se ha ido. En la plaza, una mesa y una balanza. Zarn ha llegado en una litera, porque es viejo y la guerra no le perdona.{/i}"

    "{i}Pesa el grano con una balanza de bronce. El sonido de la balanza es el sonido de la aldea: tilín, tilín, tilín.{/i}"

    show fg kazuki_en_vorgath at left with dissolve
    show fg zarn at right with dissolve

    zarn "Cuotas: dos tercios de la cosecha. El resto, para sembrar y comer. Quien no siembra, no come. Quien siembra mal, come menos. Es la ley del campo, no la mía."

    "Alcaldesa" "Con dos tercios, no llegamos a la primavera."

    zarn "Entonces lleguen a la primavera con más brazos. Los niños no cuentan para la cuota, pero cuentan para la comida. Los viejos no cuentan para nada. El que no trabaja, no mancha."

    hide fg zarn with dissolve
    show fg anselmo at right with dissolve

    "{i}Miro hacia donde están los niños.{/i}"

    kv "Que los niños se queden con las madres hasta los diez años. Después, a las cuadrillas ligeras. Que los viejos se queden en la iglesia. Que el padre Anselmo los entierre cuando toque."

    kv "Y que nadie hable de horcas. Las horcas son mala contabilidad: una horca cuesta una cuerda y mata una boca que trabaja."

    "{i}El padre Anselmo levanta la vista. Hay algo en su cara que no es miedo: es un reconocimiento terrible, como si hubiera visto ese cálculo antes, en otra aldea, con otra voz.{/i}"

    anselmo "Usted cree que nos está haciendo un favor."

    kv "No. Le estoy haciendo un trámite. No me confunda."

    hide fg anselmo with dissolve
    show fg sera_demonio at right with dissolve

    "{i}Sera habla a un lado, en voz baja.{/i}"

    sera "Si los niños crecen aquí, en diez años serán esclavos con la marca. En veinte, soldados. En treinta, capataces. Es más limpio que el pozo. Es peor."

    kv "Lo sé."

    hide fg sera_demonio with dissolve
    hide fg kazuki_en_vorgath with dissolve

    "{i}Al final del invierno, Torrava entrega ocho mil fanegas. Tres aldeanos mueren de agotamiento; se entierran sin nombre, porque Zarn no gasta bronce en los muertos.{/i}"

    "{i}Dos familias escapan a la Zona de Conflicto y llevan la noticia: \"los demonios no matan, los demonios cuentan\". El relato es peor que el relato de una horca. Una horca es un final. Una cuota es una condena. La Coalición tardará dos meses en entenderlo.{/i}"

    return "a5_e3_1"
