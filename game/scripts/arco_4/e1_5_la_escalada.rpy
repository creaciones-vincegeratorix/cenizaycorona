label a4_e1_5:
    $ vn_current_scene = "a4_e1_5"
    $ save_name = _("Arco 4 · La escalada")
    scene bg a4_e1_5 with fade

    "{i}Las llanuras se acaban y empiezan las colinas de ceniza. Tres lunas de tribus. Tres lunas de duelos, de banquetes, de filas que se mueven. He devorado once corazones. Sera ha devorado nueve.{/i}"

    "{i}Los Ojos Demoníacos nos han cambiado: ya no veo el mundo, veo su estructura, y la estructura es un menú. Cada demonio tiene un sabor. Cada combate, un plato.{/i}"

    "{i}Sera se ha vuelto más rápida y más callada. Yo me he vuelto más fuerte y más vacío. El cuerpo de Eberardo envejece un poco menos; el maná lo cose por dentro, como un sastre paciente.{/i}"

    "{i}A veces, por la noche, reza. Yo no rezo. Pero el cuerpo reza, y yo lo dejo, porque las oraciones son el único trámite que el cuerpo conserva y no quiero que se me acaben los trámites.{/i}"

    show fg eberardo_poseido at left with dissolve
    show fg sera at right with dissolve

    "{i}Una noche, junto al fuego, Sera descansa con la espada desnuda sobre las rodillas, limpiándola sin mirar la hoja.{/i}"

    sera "¿Cuántos quedan?"

    ke "¿Dónde?"

    sera "En la fila. Hasta el cráter."

    ke "No hay número. La fila no tiene final. La fila es una manera de caminar sin llegar."

    "{i}Sonríe, y es una sonrisa que le sale torcida, como la de una niña que aprendió a sonreír en un espejo roto.{/i}"

    sera "Entonces caminemos sin llegar. Ya sabes hacerlo."

    ke "Lo aprendí en la vida anterior. Hacía cola para todo."

    "{i}Ella se ríe. Yo también. Nos reímos juntos un momento, y el momento es extraño, porque hace mucho que no me río con alguien.{/i}"

    "{i}La risa con otra persona es un tipo de intimidad que no había registrado. La anoto: reírse con Sera — no usar como trámite. Pero ya es tarde; ya está usado.{/i}"

    ke "Sera. ¿Por qué me sigues?"

    "{i}Hay una larga pausa. La espada entre las manos. El fuego crepitando entre los dos.{/i}"

    sera "Porque tú no me compadeces."

    ke "Eso no es una razón. Es una ausencia de razón."

    sera "Es la única que tengo. En el mundo había mucha gente que me compadecía. Me daban techo y pan y me miraban con lástima, y la lástima es una manera lenta de escupir."

    sera "Tú me miras como quien mira un cuchillo: sin lástima, sin amor, con interés. Yo prefiero el interés. El interés no se acaba."

    ke "El interés se acaba cuando ya no sirvo."

    sera "Entonces no dejes de servir."

    "{i}Se me queda mirando. Los Ojos Demoníacos me dicen que su hilo de maná es un nudo caliente, denso, que late con una frecuencia que no es de combate ni de miedo.{/i}"

    "{i}No le pongo nombre. No le pongo nombre porque el nombre haría que fuera real, y lo real es un trámite que no sé hacer. En vez de nombre, le pongo una nota: Sera — nudo — no tocar. La nota, como todas mis notas, no sirve para nada.{/i}"

    menu:
        "{i}La primera noche juntos.{/i}"

        "Ir con ella (confiar).":
            $ vn_a4_noche_juntos = True
            hide fg sera with dissolve
            hide fg eberardo_poseido with dissolve
            scene black with fade
            return "a4_e1_6"

        "Quedarte solo junto al fuego (guardar distancia).":
            $ vn_a4_noche_juntos = False
            "{i}No me muevo del borde de las brasas. Sera aguarda un segundo, envaina la espada sin ruido y se aparta hacia las rocas.{/i}"
            "{i}Desde aquí veo cómo el nudo de su hilo de maná se enfría y se desordena en la oscuridad. La distancia vuelve a ocupar su sitio.{/i}"
            hide fg sera with dissolve
            hide fg eberardo_poseido with dissolve
            scene black with fade
            return "a4_e1_6"
