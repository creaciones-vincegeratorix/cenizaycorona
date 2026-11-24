## Arco 2 · Escena 5.2 — La oferta del noble

label a2_e5_2:
    $ vn_current_scene = "a2_e5_2"
    $ save_name = _("Arco 2 · La oferta del noble")
    scene bg a2_e5_2 with fade

    "{i}Una casa de la colina alta, con un patio y una guardia de miñones. Un hombre joven, con armadura de desfile y los ojos de un contable. Un mapa de la guerra.{/i}"
    show fg eberardo_poseido at left with dissolve
    vess "Usted es el sanador. El que cura a los F. El que cura a los esclavos. El que cura gratis en la plaza y cobra en la sombra. Me han hablado de usted, señor... ¿Tomás? Los nombres de los sanitarios no me interesan. Me interesa la mano."
    vess "Mi guerra, Tomás, es un asunto de heridos. La Coalición del Sur me paga para que le guarde el flanco este, y el flanco este lo guardan hombres que se rompen. Usted los arregla. A cambio: techo, oro, una escolta al sur y un nombre limpio."
    vess "¿Le interesa?"
    ke "¿Y el nombre limpio, cómo lo limpia?"
    "{i}(sonriendo){/i}"
    vess "Con firmas. Con sellos. Con la clase de papel que hace que un Eberardo sea un Tomás y que un Tomás sea un muerto sin antecedentes. La burocracia es la única magia que funciona, sanador. Los monstruos la temen."
    kn "Apunta. El Barón. Oro. Techo. Escolta. Nombre limpio. Y a cambio: manos en la sangre de los que se rompen por su guerra. Y la guerra del Barón es la guerra de la Coalición, y la Coalición quiere mi cabeza para ejemplo."
    kn "El Barón me compra para que no me ejecuten. El Barón me compra para que le cure a los que la Coalición le rompe. Es un chiste. Es un chiste de los que se ríen con la boca y cobran con la otra."

    return "a2_e5_3"
