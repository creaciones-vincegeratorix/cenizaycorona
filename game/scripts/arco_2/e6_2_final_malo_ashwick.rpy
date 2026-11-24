## Arco 2 · Escena 6.2 — FINAL MALO: Atrapado en Ashwick

label a2_e6_2:
    $ vn_current_scene = "a2_e6_2"
    $ save_name = _("Arco 2 · FINAL MALO: Atrapado en Ashwick")
    scene bg a2_e6_2 with fade

    "{i}Una taberna que no es una taberna. Una trampilla. Un calabozo con una rejilla. El olor a humedad, a orín, a hierro. Un carcelero que no levanta la vista.{/i}"
    show fg eberardo_poseido at center with dissolve
    kn "La trampilla se abre debajo de la mesa. La mesa es de roble y el roble pesa más que una conciencia. Caigo."
    kn "El calabozo es un saco de piedra con una rejilla, y el carcelero es un hombre que cobra por no ver, que es el oficio más viejo de Ashwick. Me quito la capucha. Me mira. Me mira la cara."
    kn "Y la cara, la cara de Eberardo, la cara del cartel, la cara que cuelga del gremio, la cara que vale cincuenta coronas, la cara que vale veinticinco muerta, la cara, la cara, la cara, me delata. El carcelero abre un libro."
    kn "El carcelero anota. El carcelero llama a la guardia. La guardia llama al capitán. El capitán llama a la Coalición. La Coalición llama a la Iglesia. Y todos llaman, y todos vienen, y todos cobran."
    kn "Me sacan de la celda al segundo día. Me atan las manos con una cuerda de cáñamo que raspa. Me llevan por un pasillo de piedra donde el eco hace que mis pasos suenen a los de un hombre más alto."
    kn "Me meten en una habitación con una mesa, un cubo, un hombre con un delantal de cuero y un rezador que reza en voz baja. El rezador reza para que confiese. El delantal no reza. El delantal hace su trabajo."
    kn "El trabajo es un trámite, y los trámites no se describen; se archivan."
    kn "Se archivan en un cuerpo que ya no es mío del todo, en un cuerpo que sangra en silencio, en un cuerpo que reza, que reza, que reza, y que no entiende que la oración no abre las celdas."
    "{i}(una voz, muy lejos, como una moneda en el fondo de un pozo){/i}"
    eb_int "...perdona... perdona... perdona..."
    kn "No. No hay perdón. Hay una tabla con clavos y un cubo y un hombre con un delantal. Hay un expediente que se cierra. Hay un cuerpo que se rompe. Hay un pozo que se seca."
    kn "Y hay una voz, la voz de un cura bueno, que se apaga, que se apaga, que se apaga, y que se queda en el fondo del pozo, diciendo perdona, perdona, perdona, como un reloj al que se le acaba la cuerda."
    kn "Me sacan a la plaza al cuarto día. La plaza del mercado, la de los esclavos, la de los tratantes, la de los carteles."
    kn "La plaza está llena, porque una ejecución es un espectáculo gratis, y en Ashwick lo gratis es lo único que llena las plazas."
    kn "Hay un cadalso de madera, con una escalera y una soga, y un sacerdote de la Iglesia que reza por mi alma, y un verdugo que afila, y un cartel nuevo, con mi cara, con el número subido: {b}100 CORONAS{/b}. Cien coronas. El doble."
    kn "Alguien los ha pagado ya por adelantado. Alguien ha comprado mi cabeza antes de que sea mía. Eso es Ashwick: te compran antes de venderte."
    kn "La gente lanza cosas. Una verdura podrida. Un hueso. Un grito. La madre del corral está en primera fila, con la niña contra el pecho, y la niña mira, y la niña no llora, que es lo peor: que no llore. Yo subo la escalera. La escalera cruje."
    kn "El cuerpo reza. El cuerpo reza y yo cuento los peldaños, uno, dos, tres, como quien cuenta monedas, como quien cuenta trámites, como quien cuenta los días que le quedan. Cuatro. Cinco. Seis."
    kn "El verdugo me pone la soga. La soga es de cáñamo, como la de las manos, y huele a cáñamo y a otros. El sacerdote reza el salmo del arrepentimiento. Yo no me arrepiento. Arrepentirse es de los que tienen a dónde volver."
    kn "Yo no tengo a dónde volver: la casa de Liria es humo, la celda de Tokio es una foto, el cuerpo de Eberardo es una prenda rota. El trámite se cierra. El expediente se archiva. El cuerpo, por dentro, por fin, se queda quieto."
    kn "Apunta. Cien coronas. Apunta la plaza. Apunta la niña. Apunta la madre. Apunta la escalera. Apunta. Que es lo que hago. Que es lo único que he hecho: apuntar. Apuntar y no hacer. Apuntar y dejar que el mundo siga su expediente."
    kn "El mundo es una oficina, y la oficina cobra, y la oficina cobra, y la oficina cobra."
    kn "El verdugo cuenta. Uno. Dos."
    ke "Tres."

    scene black with fade

    "{i}La trampilla del cadalso. El cuerpo cae. El sonido es seco, corto, administrativo. La plaza aplaude un instante, y después la plaza se vacía, porque en Ashwick los espectáculos terminan y las cervezas siguen.{/i}"

    $ vn_final_alcanzado = _("Final Malo — Atrapado en Ashwick")
    return "final_malo_2"
