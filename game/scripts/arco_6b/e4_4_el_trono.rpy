################################################################################
## Escena 4.4 — El trono, mediodía

label a6b_e4_4:
    $ vn_current_scene = "a6b_e4_4"
    $ save_name = _("Arco 6b · El trono")
    scene bg a6b_e4_4 with fade

    "{i}El salón del trono está vacío. Los esclavos han huido por las celdas. Los demonios de la guardia están muertos o huidos. Solo quedan: el trono, la mesa larga, Sera, y Kazuki.{/i}"

    "{i}Sera está herida: la herida de Kadee, en el costado, que no cierra. Se apoya en la espada.{/i}"

    show fg kazuki_en_vorgath at right with dissolve

    "{i}Kazuki está de pie, delante del trono, con las manos en los bolsillos. No tiene espada. No la necesita: tiene el cuerpo de Vorgath, los corazones devorados, el Pacto de Sangre, la Transposición. Tiene de todo. Tiene demasiado.{/i}"

    show fg ren at left with dissolve

    "{i}Ren entra. Liora entra por detrás. Las dos espadas. El reloj.{/i}"

    kv "{i}(con la cortesía de un anfitrión){/i} Por fin. Pensaba que no vendrías a comer."

    ren "{i}(con la voz rota){/i} No he venido a comer. He venido a pararte."

    kv "{i}(encogiéndose de hombros){/i} Eso dicen todos. Siéntate. Tengo vino. Tengo pan. Tengo una mesa larga y doce personas que no hablan. Podrías ser la número trece."

    ren "No.{#llano}"

    kv "Entonces, si no quieres comer, habla. Los héroes siempre quieren hablar antes de matar. Es su manera de no llegar tarde."

    hide fg ren with dissolve
    show fg sera_demonio at left with dissolve

    "{i}Sera se interpone. No entre Ren y Kazuki: entre Liora y Kazuki. Mira a Liora.{/i}"

    sera "Tú no. Yo."

    liora "{i}(con la espada corta){/i} Vale."

    "{i}Las dos se miran. Liora es mejor táctica; Sera es más rápida. Liora lleva la capa de su hermano; Sera lleva la espada de siempre. Se lanzan.{/i}"

    "{i}El combate es corto. Liora abre una vía en el brazo de Sera; Sera abre una vía en el hombro de Liora. Las dos caen. Liora se levanta. Sera no.{/i}"

    "{i}La herida del costado no cierra; la magia de Kadee, o la de Veyra, o simplemente el cuerpo de Sera, que ya no es del todo cuerpo.{/i}"

    sera "{i}(en el suelo, con la voz que se le apaga){/i} No me mires. No me compadezcas. No me des pena."

    liora "{i}(arrodillándose, con la mano en el hombro){/i} No te compadezco. Te entiendo. Por eso es peor."

    "{i}Sera se arrastra hasta Kazuki. Se sienta contra las rodillas del trono. Lo mira.{/i}"

    sera "{i}(con la voz rota){/i} ¿También tú me miras sin asco?"

    kv "{i}(sin mirarla){/i} No te miro."

    sera "Entonces me equivoqué."

    kv "{i}(al fin, mirándola){/i} No. No te equivocaste. Me equivoqué yo. Yo te acostumbré. Eso no es mirar."

    sera "{i}(sonriendo, con la boca llena de sangre){/i} Ya. Ya es tarde."

    hide fg sera_demonio with dissolve

    "{i}Cierra los ojos. Kazuki le coge la mano. Se queda quieto un momento, con la mano de Sera en la suya. Cuenta: uno, dos, tres, cuatro. Se le escapa un número. Lo repite.{/i}"

    "{i}No llora. No sabe llorar. Lleva dos vidas sin saber llorar y ya no sabe cómo se hace.{/i}"

    show fg ren at left with dissolve

    "{i}Liora se levanta. Se acerca a Ren. Le pone la mano en el hombro.{/i}"

    liora "{i}(bajo){/i} Ahora tú. Yo te cubro."

    ren "{i}(con la voz pequeña){/i} No quiero."

    liora "Ya. Pero venimos a eso."

    hide fg ren with dissolve
    hide fg kazuki_en_vorgath with dissolve

    return
