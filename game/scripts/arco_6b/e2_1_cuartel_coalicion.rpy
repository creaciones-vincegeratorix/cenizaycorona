################################################################################
## Escena 2.1 — Cuartel de la Coalición, Millishion, noche

label a6b_e2_1:
    $ vn_current_scene = "a6b_e2_1"
    $ save_name = _("Arco 6b · Cuartel de la Coalición")
    scene bg a6b_e2_1 with fade

    "{i}Una habitación de piedra con una cama estrecha, un escritorio, un espejo sin marco. La ropa de cama huele a lavanda y a moho.{/i}"

    "{i}En la mesa, el uniforme del héroe: blanco y dorado, con el sello del Hombre Coronado. Ren no se lo ha probado.{/i}"

    show fg ren at center with dissolve

    ren "No he dormido. He contado las grietas del techo: cuarenta y siete. He contado los azulejos de la pared: doscientos doce."

    ren "He contado las veces que he mirado el reloj: no sirve de nada, porque el reloj no dice la hora que es, dice la hora que era."

    ren "Me han dado una espada. La he desenvainado una vez. La he vuelto a envainar. No sé sostenerla. En el instituto, lo único que sostenía bien era el bolígrafo y el móvil."

    ren "El móvil no funciona aquí. Lo he mirado cuarenta veces. Pantalla negra. Sin cobertura. Sin casa."

    "{i}Se levanta, coge una taza de barro del escritorio. La taza está rota: una grieta en el asa. La mira.{/i}"

    ren "{i}(bajo){/i} Una vez. Solo una vez. Solo para ver."

    "{i}Mira el reloj. Gira la corona. El aire se tensa. La taza se recompone, entera, con la grieta desaparecida.{/i}"

    "{i}Y algo desaparece con ella: el sabor del pan de melón que compraba en la tienda de la esquina, el olor exacto, la voz del dependiente. Se queda sin eso. No lo nota hasta que intenta recordarlo y no puede.{/i}"

    ren "{i}(con la taza entera en la mano, llorando sin ruido){/i} No. No. No."

    "{i}Una voz detrás de él.{/i}"

    kadee "No lo hagas más."

    "{i}Kadee, veinte años, el pelo corto, una cicatriz que le cruza la mejilla izquierda desde la oreja hasta la comisura. Lleva la espada al costado, no a la espalda: una espadachín de verdad, que sabe que la espalda es para los muertos.{/i}"

    ren "{i}(escondiendo la taza){/i} No he hecho nada."

    kadee "Has rehecho una taza. Y te ha costado algo. Lo noto en la cara. Te has llevado algo de la boca."

    ren "¿Cómo lo sabes?"

    kadee "Porque yo también he pagado. Mi hermano pagó. Todo el mundo paga. Lo que importa es si lo haces otra vez."

    ren "¿Vas a impedírmelo?"

    kadee "No. Voy a enseñarte a sostener la espada. Si vas a morir, que sea con la empuñadura en la mano y no con el reloj."

    "{i}Le pone la espada en la mano. Le corrige los dedos. La postura. El peso. Ren es malo. Malísimo. Se equivoca con los pies, con los hombros, con la respiración. Kadee no se ríe. Solo corrige.{/i}"

    ren "¿Por qué me proteges?"

    kadee "Porque eres torpe. Y la gente torpe se rinde tarde."

    ren "{i}(con una risa que no es risa){/i} Ese es el cumplido más raro que me han hecho."

    kadee "No es un cumplido. Es un diagnóstico."

    "{i}La deja en la mano. Ren la sostiene. Le tiembla. La sostiene un segundo más.{/i}"

    kadee "No tienes que ser un héroe. Solo tienes que llegar al cráter."

    "{i}Se va. Ren se queda con la espada. La baja. La sube. La baja. En el espejo sin marco, su reflejo tiene diecisiete años y los ojos de alguien que ha contado demasiadas grietas.{/i}"

    hide fg ren with dissolve

    return
