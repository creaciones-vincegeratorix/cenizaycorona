################################################################################
## Escena 2.1 — Cancillería de la Ceniza, un martes cualquiera

label a6_e2_1:
    $ vn_current_scene = "a6_e2_1"
    $ save_name = _("Arco 6 · Cancillería de la Ceniza")
    scene bg a6_e2_1 with fade

    "{i}Cancillería de la Ceniza, un martes cualquiera.{/i}"

    "{i}Aquí el imperio se parece sospechosamente a una oficina de Shinjuku. Hay carpetas. Hay sellos. Hay una cola.{/i}"

    show fg kazuki_en_vorgath at center with dissolve

    kn "Y hay una cola. Siempre hay una cola."

    kn "Creí que al llegar a ser el dueño del mundo se me iba a acabar la cola y resulta que la cola ahora soy yo el que la forma y la miro desde el otro lado y sigue sin avanzar."

    "{i}El canciller es un demonio de la raza Migurd, joven, eficiente, con ojos que leen maná y con una paciencia de santo.{/i}"

    "Canciller" "Señor. Cuatro cosas. Primera: el cupo de grano de Milis baja un ocho por ciento. Segunda: tres aldeas del norte piden rebaja de tributo por las heladas."

    "Canciller" "Tercera: la cuota de sangre del mes no se ha cerrado. Cuarta: hay una revuelta en un distrito de Asura."

    kv "Cuarta primero."

    "Canciller" "¿Y si matamos al cabeza?"

    kv "No. Póngalo en la cola."

    "Canciller" "{i}(apuntando){/i} Señor. Es la cuarta de la cola de mañana."

    kn "Poner una revuelta en la cola. Ahora entiendo por qué a los dictadores les dura el pelo."

    kn "No es el poder: es la satisfacción enferma de que una revuelta pueda esperar a un martes."

    hide fg kazuki_en_vorgath with dissolve

    return
