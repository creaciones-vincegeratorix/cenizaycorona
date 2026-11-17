################################################################################
## script.rpy — Guion inicial de la novela visual.
##
## Este archivo es una demo funcional para validar el proyecto y el pipeline
## de compilación. Reemplázalo (o divídelo en varios archivos dentro de
## game/) con el guion real de tu historia.

## Personajes.
define e = Character("Erika", color='#e0588f')
define t = Character("Tomás", color='#7ec8ff')


label start:

    scene black

    "La ciudad aún dormía cuando la señal entró por la ventana."

    t "¿Ya estás despierta? Llevo horas mirando el diagrama y no cuadra."

    e "Bienvenido a Visual Novel AI."

    e "Este guion de ejemplo valida que el proyecto compila para Windows, Linux y Android."

    e "La estructura ya está lista: escribe tu historia aquí y coloca tus assets en game/images y game/audio."

    menu:

        "¿Qué quieres hacer primero?"

        "Explorar el estudio":
            e "El estudio está lleno de bocetos, notas y pantalla en blanco."
            "Recorriste el estudio de punta a punta."

        "Mirar por la ventana":
            e "La ciudad despierta poco a poco, igual que las ideas."
            "Observaste la ciudad por un largo rato."

    e "Todo listo. Ahora sí: a escribir tu historia."

    "FIN de la demo."

    return
