## Arco 2 · Escena 4.1 — El mercado, mediodía

label a2_e4_1:
    $ vn_current_scene = "a2_e4_1"
    $ save_name = _("Arco 2 · El mercado, mediodía")
    scene black with fade
    centered "{size=34}{b}Capítulo 4 — La bestia{/b}{/size}"
    scene bg a2_e4_1 with fade

    "{i}La plaza del mercado, con los puestos de especias y el corral de esclavos. Un silencio raro, como si la ciudad hubiera tragado. Un graznido que no es de pájaro.{/i}"
    show fg eberardo_poseido at center with dissolve
    kn "El monstruo entra por el lado del puerto, porque los monstruos que entran en Ashwick entran por donde huele a pescado, que es el olor que más se parece al de su cueva."
    kn "Es un garm de rango C, un bicho de cuatro patas con la espalda de escamas y la cabeza de caballo podrido, y viene arrastrando una cadena de un barco, una cadena que se le ha clavado en la pata y que arrastra y suena, suena, suena, como un reloj de pendiente."
    kn "La gente grita. Los tratantes gritan. Los guardias gritan. El garm no grita. El garm tiene hambre, y el hambre no grita: muerde."
    kn "Los aventureros del gremio salen corriendo con las armas medio desenvainadas: los F delante, porque los F son los que pagan las cervezas, los D detrás, los C esperando a ver por dónde va."
    kn "El garm levanta a un tratante con la cabeza y lo estrella contra el corral. No lo describe nadie. No hace falta. El corral se abre. La mercancía se mueve."
    kn "Y yo, yo me quedo de pie, con las manos en las alforjas, mirando, porque el cuerpo no huye. El cuerpo se queda quieto, con una curiosidad que no es mía. El cuerpo mira al garm como quien mira a un pariente."
    kn "Nota: el garm es rango C. Un C es un problema serio para cuatro F y un D. Un C es un problema mediano para dos B. Un C es un problema pequeño para un A."
    kn "Para mí, que soy un F con un cuerpo prestado y una arte prohibida que no domina, un C es un problema grande."
    kn "Un C es la excusa perfecta para que la ciudad se vacíe, para que el gremio se ocupe, para que la caravana de Corvin salga con la ciudad distraída. Un C es una puerta. Las puertas se abren."

    return "a2_e4_2"
