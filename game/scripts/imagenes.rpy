################################################################################
## imagenes.rpy — Cargador dinámico de imágenes renderizadas.
##
## Lee las imágenes de los conjuntos 'nanobanana', 'minimax', 'qwen-v1',
## 'qwen-v2' y 'qwen-v3' según la preferencia `persistent.image_set` (por
## defecto 'nanobanana'). Si un asset no existe en el conjunto elegido, aplica
## respaldo automático siguiendo el orden:
##   nanobanana -> minimax -> qwen-v1 -> qwen-v2 -> qwen-v3
##
## build.sh comprime guion/render/renders/ a game/images/renders/<conjunto>/
## y el menú principal a game/images/gui/main_menu_bg.jpg en cada compilación
## (esos archivos generados no se suben a git).
## Si no existe la imagen en ningún conjunto, muestra pantalla en negro
## (escenas) o nada transparente (personajes FG).

## Mostrar los personajes (sprites fg). Por defecto desactivado: sólo se ven los
## fondos. Configurable en Preferencias ("Mostrar personajes").
default persistent.vn_show_fg = False

## Conjunto de imágenes preferido por el jugador (por defecto Nano Banana).
default persistent.image_set = "nanobanana"

init -10 python:
    import os

    ## Si se ejecuta desde el árbol de fuentes local, añade guion/render al
    ## searchpath para detectar automáticamente guion/render/renders/{nanobanana,minimax,qwen}/
    _local_render_root = os.path.join(config.basedir, 'guion', 'render')
    if os.path.isdir(_local_render_root) and _local_render_root not in config.searchpath:
        config.searchpath.append(_local_render_root)

    ## Orden canónico de conjuntos de imágenes y cadena de respaldo.
    VN_IMAGE_SETS = ('nanobanana', 'minimax', 'qwen-v1', 'qwen-v2', 'qwen-v3')
    VN_FALLBACK_ORDER = ('nanobanana', 'minimax', 'qwen-v1', 'qwen-v2', 'qwen-v3')

    VN_IMAGE_SET_LABELS = {
        'nanobanana': 'Nano Banana',
        'minimax': 'MiniMax',
        'qwen-v1': 'Qwen v1',
        'qwen-v2': 'Qwen v2',
        'qwen-v3': 'Qwen v3',
    }

    ## Subcarpetas de arco usadas en renders/nanobanana/ en desarrollo local.
    _VN_ARC_DIRS = {
        'a0': '0-introduccion',
        'a1': '1-un-nuevo-mundo',
        'a2': '2-escape',
        'a3': '3-viaje-al-continente-demoniaco',
        'a4': '4-logro-ser-el-senor-demonio',
        'a5': '5-guerra-contra-los-humanos',
        'a6': '6-overlord',
        'a6b': '6b-heroe-victoria',
        'a6c': '6c-heroe-muerte-paz',
        'a7': '7-finales-malos',
    }

    ## Compatibilidad con el valor antiguo 'qwen' y valor por defecto 'nanobanana'.
    if persistent.image_set == 'qwen':
        persistent.image_set = 'qwen-v1'
    if persistent.image_set not in VN_IMAGE_SETS:
        persistent.image_set = 'nanobanana'

    VN_SCENE_IDS = {
        'a0_e1_1': 'a0-e1.1-s1-celda-numero-4',
        'a0_e1_2': 'a0-e1.2-s1-oficina-de-tramites',
        'a0_e1_3': 'a0-e1.3-s1-sala-de-visitas',
        'a0_e1_4': 'a0-e1.4-s1-las-ultimas-notas',
        'a0_e2_1': 'a0-e2.1-s1-tren-de-las-siete',
        'a0_e2_2': 'a0-e2.2-s1-la-detencion',
        'a0_e2_3': 'a0-e2.3-s1-sala-de-identificacion',
        'a0_e2_4': 'a0-e2.4-s1-meses-despues',
        'a0_e3_1': 'a0-e3.1-s1-corredor-de-la-muerte',
        'a0_e3_2': 'a0-e3.2-s1-la-sala',
        'a0_e3_3': 'a0-e3.3-s1-la-caida',
        'a0_e4_1': 'a0-e4.1-s1-quirofano-del-otro-mundo',
        'a1_e1_1': 'a1-e1.1-s1-orilla-del-camino',
        'a1_e1_2': 'a1-e1.2-s1-reflejos',
        'a1_e1_3': 'a1-e1.3-s1-primer-oficio',
        'a1_e1_4': 'a1-e1.4-s1-el-cura-que-cura',
        'a1_e1_5': 'a1-e1.5-s1-el-reflejo',
        'a1_e2_1': 'a1-e2.1-s1-agua-quieta',
        'a1_e2_2': 'a1-e2.2-s1-decision-inquilino',
        'a1_e2_3': 'a1-e2.3-s1-la-ropa-prestada',
        'a1_e2_4': 'a1-e2.4-s1-dialogo-con-el-inquilino',
        'a1_e2_5': 'a1-e2.5-s1-la-ermita',
        'a1_e3_1': 'a1-e3.1-s1-la-casa-del-cura',
        'a1_e3_2': 'a1-e3.2-s1-la-cena',
        'a1_e3_3': 'a1-e3.3-s1-primera-noche',
        'a1_e3_4': 'a1-e3.4-s1-confesion-a-mara',
        'a1_e3_5': 'a1-e3.5-s1-el-diario',
        'a1_e4_1': 'a1-e4.1-s1-reloj-de-arena',
        'a1_e4_2': 'a1-e4.2-s1-corte-a-negro',
        'a1_e4_3': 'a1-e4.3-s1-el-testimonio',
        'a1_e4_4': 'a1-e4.4-s1-decision-la-testigo',
        'a1_e4_5': 'a1-e4.5-s1-el-rehen',
        'a1_e4_6': 'a1-e4.6-s1-negar',
        'a1_e5_1': 'a1-e5.1-s1-la-campana',
        'a1_e5_2': 'a1-e5.2-s1-negociar-reflejos',
        'a1_e5_3': 'a1-e5.3-s1-la-puerta',
        'a1_e6_1': 'a1-e6.1-s1-decision-la-huida',
        'a1_e6_2': 'a1-e6.2-s1-el-valle',
        'a1_e6_3': 'a1-e6.3-s1-ventana-y-caballo',
        'a1_e6_4': 'a1-e6.4-s1-final-malo-confesion',
        'a1_e6_5': 'a1-e6.5-s1-final-malo-atrapado',
        'a1_e6_6': 'a1-e6.6-s1-final-malo-rehen',
        'a2_e1_1': 'a2-e1.1-s1-huida-alba',
        'a2_e1_2': 'a2-e1.2-s1-el-vado',
        'a2_e1_3': 'a2-e1.3-s1-la-senal',
        'a2_e1_4': 'a2-e1.4-s1-el-rio',
        'a2_e1_5': 'a2-e1.5-s1-la-ermita',
        'a2_e1_6': 'a2-e1.6-s1-el-valle-se-abre',
        'a2_e2_1': 'a2-e2.1-s1-puerta-de-ashwick',
        'a2_e2_2': 'a2-e2.2-s1-mercado-de-esclavos',
        'a2_e2_3': 'a2-e2.3-s1-como-ganar-el-pasaje',
        'a2_e2_4': 'a2-e2.4-s1-la-plaza',
        'a2_e2_5': 'a2-e2.5-s1-corvin',
        'a2_e2_6': 'a2-e2.6-s1-el-grifo-roto',
        'a2_e2_7': 'a2-e2.7-s1-nombre-falso',
        'a2_e3_1': 'a2-e3.1-s1-gremio-de-aventureros',
        'a2_e3_2': 'a2-e3.2-s1-tablon-de-recompensas',
        'a2_e3_3': 'a2-e3.3-s1-como-moverse',
        'a2_e3_4': 'a2-e3.4-s1-quedarse',
        'a2_e3_5': 'a2-e3.5-s1-corvin-opcion',
        'a2_e3_6': 'a2-e3.6-s1-dagna',
        'a2_e3_7': 'a2-e3.7-s1-calle-de-noche',
        'a2_e4_1': 'a2-e4.1-s1-mercado-mediodia',
        'a2_e4_2': 'a2-e4.2-s1-lo-que-se-despierta',
        'a2_e4_3': 'a2-e4.3-s1-la-escapada',
        'a2_e4_4': 'a2-e4.4-s1-devorar',
        'a2_e4_5': 'a2-e4.5-s1-el-despues',
        'a2_e5_1': 'a2-e5.1-s1-el-cuerpo-cambia',
        'a2_e5_2': 'a2-e5.2-s1-oferta-del-noble',
        'a2_e5_3': 'a2-e5.3-s1-el-precio',
        'a2_e5_4': 'a2-e5.4-s1-la-campana',
        'a2_e5_5': 'a2-e5.5-s1-el-robo',
        'a2_e5_6': 'a2-e5.6-s1-el-camino',
        'a2_e6_1': 'a2-e6.1-s1-puerta-sur',
        'a2_e6_2': 'a2-e6.2-s1-final-malo-ashwick',
        'a2_e6_3': 'a2-e6.3-s1-la-luna-nueva',
        'a2_e6_4': 'a2-e6.4-s1-puerto-ceniza',
        'a3_e1_1': 'a3-e1.1-s1-zanto',
        'a3_e1_2': 'a3-e1.2-s1-mercante-de-las-jaulas',
        'a3_e1_3': 'a3-e1.3-s1-el-cruce',
        'a3_e1_4': 'a3-e1.4-s1-puerto-viento',
        'a3_e2_1': 'a3-e2.1-s1-puente-del-canal',
        'a3_e2_2': 'a3-e2.2-s1-los-cazadores',
        'a3_e2_3': 'a3-e2.3-s1-orilla-del-puente',
        'a3_e3_1': 'a3-e3.1-s1-segundo-grupo',
        'a3_e3_2': 'a3-e3.2-s1-cae-del-puente',
        'a3_e3_3': 'a3-e3.3-s1-lo-que-se-rompe',
        'a3_e4_1': 'a3-e4.1-s1-el-campamento',
        'a3_e4_2': 'a3-e4.2-s1-casa-ventanas-tapiadas',
        'a3_e4_3': 'a3-e4.3-s1-el-sindrome',
        'a3_e4_4a': 'a3-e4.4-s1-confesion',
        'a3_e4_4b': 'a3-e4.4-s2-mentira',
        'a3_e5_1': 'a3-e5.1-s1-carretera-de-ceniza',
        'a3_e5_2': 'a3-e5.2-s1-aldea-migurd',
        'a3_e5_3': 'a3-e5.3-s1-ojos-demoniacos',
        'a3_e5_4a': 'a3-e5.4-s1-kurasuma',
        'a3_e5_4b': 'a3-e5.4-s2-bosque-petrificado',
        'a3_e5_4c': 'a3-e5.4-s3-precio-del-ojo',
        'a3_e6_1': 'a3-e6.1-s1-la-presa',
        'a3_e6_2': 'a3-e6.2-s1-corazon-que-late',
        'a3_e6_3': 'a3-e6.3-s1-la-transformacion',
        'a3_e6_4a': 'a3-e6.4-s1-negativa-de-sera',
        'a3_e6_4b': 'a3-e6.4-s2-no-devorar',
        'a3_e7_1': 'a3-e7.1-s1-el-despertar',
        'a3_e7_2': 'a3-e7.2-s1-el-precio',
        'a3_e7_3': 'a3-e7.3-s1-la-separacion',
        'a3_e7_4': 'a3-e7.4-s1-final-malo-no-llega',
        'a3_e7_5': 'a3-e7.5-s1-cierre-ruta-oscura',
        'a4_e1_1': 'a4-e1.1-s1-llanuras-de-gaslow',
        'a4_e1_2': 'a4-e1.2-s1-campamento-arralla',
        'a4_e1_3': 'a4-e1.3-s1-el-duelo',
        'a4_e1_4': 'a4-e1.4-s1-banquete-del-corazon',
        'a4_e1_5': 'a4-e1.5-s1-la-escalada',
        'a4_e1_6': 'a4-e1.6-s1-peldano-dieciseis',
        'a4_e2_1': 'a4-e2.1-s1-carretera-de-ceniza-2',
        'a4_e2_2': 'a4-e2.2-s1-rikarisu',
        'a4_e2_3': 'a4-e2.3-s1-peticion-de-audiencia',
        'a4_e3_1': 'a4-e3.1-s1-salon-sin-techo',
        'a4_e3_2': 'a4-e3.2-s1-historias-inventadas',
        'a4_e3_3': 'a4-e3.3-s1-el-secreto',
        'a4_e4_1': 'a4-e4.1-s1-tres-fauces',
        'a4_e4_2': 'a4-e4.2-s1-banquete-luna-verde',
        'a4_e4_3': 'a4-e4.3-s1-trastienda-del-banquete',
        'a4_e5_1': 'a4-e5.1-s1-vorgath-se-duerme',
        'a4_e5_2': 'a4-e5.2-s1-el-golpe-que-no-basta',
        'a4_e6_1': 'a4-e6.1-s1-lo-que-hay-que-hacer',
        'a4_e6_2': 'a4-e6.2-s1-dos-almas',
        'a4_e6_3': 'a4-e6.3-s1-el-traje-nuevo',
        'a4_e7_1': 'a4-e7.1-s1-manana-del-trono',
        'a4_e7_2': 'a4-e7.2-s1-senora-de-la-maldad',
        'a4_e7_3': 'a4-e7.3-s1-ramas-y-finales',
        'a5_e1_1': 'a5-e1.1-s1-garganta-del-trono',
        'a5_e1_2': 'a5-e1.2-s1-sala-del-consejo',
        'a5_e1_3': 'a5-e1.3-s1-contabilidad-de-la-guerra',
        'a5_e2_1': 'a5-e2.1-s1-los-exploradores',
        'a5_e2_2': 'a5-e2.2-s1-el-ultimatum',
        'a5_e2_3': 'a5-e2.3-s1-trabajo',
        'a5_e2_4': 'a5-e2.4-s1-sacrificio',
        'a5_e2_5': 'a5-e2.5-s1-ejemplaridad',
        'a5_e3_1': 'a5-e3.1-s1-sala-de-los-vitrales',
        'a5_e3_2': 'a5-e3.2-s1-el-general-varga',
        'a5_e3_3': 'a5-e3.3-s1-cruzada-de-los-pobres',
        'a5_e4_1': 'a5-e4.1-s1-barco-de-romelia',
        'a5_e4_2': 'a5-e4.2-s1-encuentro-que-no-hay',
        'a5_e4_3': 'a5-e4.3-s1-el-libro-de-las-dos',
        'a5_e5_1': 'a5-e5.1-s1-brumalbajo-otra-vez',
        'a5_e5_2': 'a5-e5.2-s1-manana-de-la-batalla',
        'a5_e5_3': 'a5-e5.3-s1-las-once-horas',
        'a5_e6_1': 'a5-e6.1-s1-piedra-nieve',
        'a5_e6_2': 'a5-e6.2-s1-pacto-de-sangre',
        'a5_e7_1': 'a5-e7.1-s1-mapa-de-invierno',
        'a6_e1_1': 'a6-e1.1-s1-palacio-de-asura',
        'a6_e1_2': 'a6-e1.2-s1-discurso-que-no-hay',
        'a6_e2_1': 'a6-e2.1-s1-cancilleria',
        'a6_e2_2': 'a6-e2.2-s1-marca-de-sangre',
        'a6_e2_3': 'a6-e2.3-s1-informe-de-sera',
        'a6_e3_1': 'a6-e3.1-s1-archivo-de-la-resistencia',
        'a6_e3_2': 'a6-e3.2-s1-conversacion-con-la-sombra',
        'a6_e3_3': 'a6-e3.3-s1-carta-del-barco',
        'a6_e4_1': 'a6-e4.1-s1-cuerpo-que-no-envejece',
        'a6_e4_2': 'a6-e4.2-s1-destello-de-eberardo',
        'a6_e4_3': 'a6-e4.3-s1-habitacion-de-sera',
        'a6_e5_1': 'a6-e5.1-s1-escritorio-siglos-despues',
        'a6_e5_2': 'a6-e5.2-s1-espejo-de-la-cancilleria',
        'a6_e5_3': 'a6-e5.3-s1-las-notas',
        'a6b_e1_1': 'a6b-e1.1-s1-plaza-catedral',
        'a6b_e1_2': 'a6b-e1.2-s1-primer-circulo',
        'a6b_e1_3': 'a6b-e1.3-s1-nino-del-circulo',
        'a6b_e1_4': 'a6b-e1.4-s1-la-plaza-tarde',
        'a6b_e2_1': 'a6b-e2.1-s1-cuartel-coalicion',
        'a6b_e2_2': 'a6b-e2.2-s1-consejo-de-guerra',
        'a6b_e2_3': 'a6b-e2.3-s1-estudio-de-la-sabia',
        'a6b_e2_4': 'a6b-e2.4-s1-espejo-de-rikarisu',
        'a6b_e3_1': 'a6b-e3.1-s1-campamento-de-la-condesa',
        'a6b_e3_2': 'a6b-e3.2-s1-tarem-aldea-vacia',
        'a6b_e3_3': 'a6b-e3.3-s1-desfiladero-espada-santa',
        'a6b_e3_4': 'a6b-e3.4-s1-mina-del-crater',
        'a6b_e4_1': 'a6b-e4.1-s1-corte-de-vorgath',
        'a6b_e4_2': 'a6b-e4.2-s1-primer-salon',
        'a6b_e4_3': 'a6b-e4.3-s1-altar-transposicion',
        'a6b_e4_4': 'a6b-e4.4-s1-el-trono',
        'a6b_e4_5': 'a6b-e4.5-s1-trono-la-pelea',
        'a6b_e4_6': 'a6b-e4.6-s1-corte-despues',
        'a6b_e5_1': 'a6b-e5.1-s1-tarem-seis-meses',
        'a6b_e5_2': 'a6b-e5.2-s1-campo-de-las-lapidas',
        'a6b_e5_3': 'a6b-e5.3-s1-la-puerta',
        'a6b_e5_4': 'a6b-e5.4-s1-lo-que-queda',
        'a6c_e1_1': 'a6c-e1.1-s1-campamento-del-heroe',
        'a6c_e1_2': 'a6c-e1.2-s1-corte-rikarisu-noche',
        'a6c_e1_3': 'a6c-e1.3-s1-paso-del-lamento',
        'a6c_e1_4': 'a6c-e1.4-s1-el-campo-despues',
        'a6c_e1_5': 'a6c-e1.5-s1-rikarisu-noticia',
        'a6c_e2_1': 'a6c-e2.1-s1-campamento-humano',
        'a6c_e2_2': 'a6c-e2.2-s1-decision-de-sera',
        'a6c_e2_3': 'a6c-e2.3-s1-tienda-del-senor',
        'a6c_e2_4': 'a6c-e2.4-s1-cuerpo-de-vorgath',
        'a6c_e3_1': 'a6c-e3.1-s1-la-tienda-despacio',
        'a6c_e3_2': 'a6c-e3.2-s1-el-llanto',
        'a6c_e4_1': 'a6c-e4.1-s1-demonios-sin-senor',
        'a6c_e4_2': 'a6c-e4.2-s1-los-humanos',
        'a6c_e4_3': 'a6c-e4.3-s1-mesa-en-liria',
        'a6c_e4_4': 'a6c-e4.4-s1-las-clausulas',
        'a6c_e4_5': 'a6c-e4.5-s1-la-firma',
        'a6c_e5_1': 'a6c-e5.1-s1-epilogo',
        'a7_e1_1': 'a7-e1.1-s1-vestibulo-casa-liria',
        'a7_e1_2': 'a7-e1.2-s1-suelo-de-la-cocina',
        'a7_e1_3': 'a7-e1.3-s1-sotano-de-la-taberna',
        'a7_e1_4': 'a7-e1.4-s1-plaza-de-liria',
        'a7_e2_1': 'a7-e2.1-s1-plaza-ashwick',
        'a7_e2_2': 'a7-e2.2-s1-jaula-del-gremio',
        'a7_e2_3': 'a7-e2.3-s1-ejecucion-ashwick',
        'a7_e3_1': 'a7-e3.1-s1-camino-de-la-costa',
        'a7_e3_2': 'a7-e3.2-s1-barranco-seco',
        'a7_e3_3': 'a7-e3.3-s1-barranco-de-noche',
        'a7_e4_1': 'a7-e4.1-salon-crater',
        'a7_e4_2': 'a7-e4.2-s1-sala-de-debajo',
        'a7_e4_3': 'a7-e4.3-s1-borde-del-crater',
        'a7_e5_1': 'a7-e5.1-s1-campo-brumalbajo',
        'a7_e5_2': 'a7-e5.2-s1-tienda-varga',
        'a7_e5_3': 'a7-e5.3-s1-patio-fortaleza',
        'a7_e6_1': 'a7-e6.1-s1-entre-dos-cuerpos',
        'a7_e6_2': 'a7-e6.2-s1-cuerpo-en-el-suelo',
    }

    VN_FG_CHARS = [
        'kazuki_moderno',
        'eberardo',
        'eberardo_poseido',
        'vorgath',
        'kazuki_en_vorgath',
        'sera',
        'sera_demonio',
        'elena',
        'elena_adulta',
        'mara',
        'luz_simbolo',
        'ren',
        'romelia',
        'varga',
        'duran',
        'gorza',
        'zarn',
        'anselmo',
    ]

    def vn_get_image_set():
        return persistent.image_set if persistent.image_set in VN_IMAGE_SETS else "nanobanana"

    def vn_fallback_chain(model_key=None):
        """Cadena de resolución: conjunto elegido primero y luego el respaldo
        canónico nanobanana -> minimax -> qwen-v1 -> qwen-v2 -> qwen-v3."""
        if model_key is None or model_key not in VN_IMAGE_SETS:
            model_key = vn_get_image_set()
        chain = [model_key]
        for s in VN_FALLBACK_ORDER:
            if s not in chain:
                chain.append(s)
        return chain

    _vn_direct_path_cache = {}

    def vn_resolve_direct_render_path(kind, asset_id, model_key):
        """Busca un render exclusivamente en `model_key` (sin respaldo)."""
        cache_key = (kind, asset_id, model_key)
        if cache_key in _vn_direct_path_cache:
            return _vn_direct_path_cache[cache_key]

        ## 'qwen-v2' -> modelo base 'qwen', variante preferida 'v02'.
        if model_key.startswith("qwen-v") and model_key[-1].isdigit():
            base_key, variant = "qwen", "v0" + model_key[-1]
        else:
            base_key, variant = model_key, "v01"

        roots = (
            "images/renders/{}".format(model_key),
            "renders/{}".format(model_key),
            "renders/{}".format(base_key),
            "images/{}".format(model_key),
        )
        stems = [asset_id, "{}-{}".format(asset_id, variant)]
        if model_key.startswith("qwen-v"):
            stems = ["{}-{}".format(asset_id, variant), asset_id]
            stems += ["{}-{}".format(asset_id, v)
                      for v in ("v01", "v02", "v03") if v != variant]
        exts = ("jpg", "png", "webp", "jpeg")

        found = None
        if kind == "scene":
            arc_prefix = asset_id.split("-", 1)[0]
            arc_dir = _VN_ARC_DIRS.get(arc_prefix)
            for root in roots:
                for stem in stems:
                    for ext in exts:
                        cand = "{}/{}/{}.{}".format(root, asset_id, stem, ext)
                        if renpy.loadable(cand):
                            found = cand
                            break
                    if found:
                        break
                if found:
                    break
                if arc_dir:
                    for stem in stems:
                        for ext in exts:
                            cand = "{}/{}/{}.{}".format(root, arc_dir, stem, ext)
                            if renpy.loadable(cand):
                                found = cand
                                break
                        if found:
                            break
                if found:
                    break
                for ext in exts:
                    cand = "{}/{}.{}".format(root, asset_id, ext)
                    if renpy.loadable(cand):
                        found = cand
                        break
                if found:
                    break
        else:
            for root in roots:
                cand_anim = "{}/fg/{}/anim.json".format(root, asset_id)
                if renpy.loadable(cand_anim):
                    found = cand_anim
                    break
                for stem in stems:
                    for ext in exts:
                        cand = "{}/fg/{}/{}.{}".format(root, asset_id, stem, ext)
                        if renpy.loadable(cand):
                            found = cand
                            break
                    if found:
                        break
                if found:
                    break
                for ext in exts:
                    cand = "{}/fg/{}.{}".format(root, asset_id, ext)
                    if renpy.loadable(cand):
                        found = cand
                        break
                if found:
                    break
                for ext in exts + ("gif",):
                    cand = "{}/00-personajes-fg/fg-{}.{}".format(root, asset_id, ext)
                    if renpy.loadable(cand):
                        found = cand
                        break
                if found:
                    break

        _vn_direct_path_cache[cache_key] = found
        return found

    def vn_resolve_render_with_set(kind, asset_id, model_key=None, fallback=True):
        """Resuelve `(ruta, conjunto)` siguiendo el conjunto activo y la cadena
        de respaldo (nanobanana -> minimax -> qwen-v1 -> qwen-v2 -> qwen-v3)."""
        chain = vn_fallback_chain(model_key) if fallback else [model_key or vn_get_image_set()]
        for key in chain:
            path = vn_resolve_direct_render_path(kind, asset_id, key)
            if path:
                return path, key

        if fallback:
            exts = ("jpg", "png", "webp", "jpeg")
            if kind == "scene":
                for ext in exts:
                    cand = "images/bg/{}.{}".format(asset_id, ext)
                    if renpy.loadable(cand):
                        return cand, "bg"
            else:
                for ext in exts:
                    cand = "images/fg/{}.{}".format(asset_id, ext)
                    if renpy.loadable(cand):
                        return cand, "fg"
                    cand = "images/chars/{}.{}".format(asset_id, ext)
                    if renpy.loadable(cand):
                        return cand, "chars"
        return None, None

    def vn_resolve_render_path(kind, asset_id, model_key=None, fallback=True):
        """Resuelve la ruta cargable de una imagen (con respaldo por defecto)."""
        path, _ = vn_resolve_render_with_set(kind, asset_id, model_key=model_key, fallback=fallback)
        return path

    _vn_status_cache = {}

    def vn_image_set_status():
        """Devuelve un texto descriptivo (traducible) para la pantalla de Preferencias."""
        model_key = vn_get_image_set()
        cache_key = (model_key, _preferences.language)
        if cache_key in _vn_status_cache:
            return _vn_status_cache[cache_key]
        direct_scenes = 0
        total_scenes = 0
        for sid in VN_SCENE_IDS.values():
            if vn_resolve_direct_render_path("scene", sid, model_key):
                direct_scenes += 1
                total_scenes += 1
            elif vn_resolve_render_path("scene", sid, model_key, fallback=True):
                total_scenes += 1
        direct_fg = 0
        total_fg = 0
        for ck in VN_FG_CHARS:
            if vn_resolve_direct_render_path("fg", ck, model_key):
                direct_fg += 1
                total_fg += 1
            elif vn_resolve_render_path("fg", ck, model_key, fallback=True):
                total_fg += 1
        label = VN_IMAGE_SET_LABELS.get(model_key, model_key)
        if direct_scenes == 0 and direct_fg == 0:
            msg = ___("Conjunto activo: [label] — sin renders propios (respaldo activo: [total_scenes] escenas y [total_fg] personajes).")
        else:
            msg = ___("Conjunto activo: [label] — [direct_scenes] escenas y [direct_fg] personajes propios (con respaldo: [total_scenes] escenas y [total_fg] personajes).")
        _vn_status_cache[cache_key] = msg
        return msg

    def vn_main_menu_bg_path():
        """Devuelve la ruta del fondo del menú principal si existe."""
        for cand in (
            "images/gui/main_menu_bg.jpg",
            "images/gui/main_menu_bg.png",
            "renders/00-menu-principal.jpeg",
            "renders/00-menu-principal.jpg",
            "renders/00-menu-principal.png",
        ):
            if renpy.loadable(cand):
                return cand
        return None

    def _vn_main_menu_bg_displayable(st, at):
        path = vn_main_menu_bg_path()
        if path:
            return Transform(path, xysize=(1280, 720), fit="cover", xalign=0.5, yalign=0.5), None
        return Solid("#0a0a0c"), None

    def _vn_scene_displayable(st, at, scene_id):
        path = vn_resolve_render_path("scene", scene_id)
        if path:
            return Fixed(
                Solid("#000000"),
                Transform(path, xysize=(1280, 720), fit="contain", xalign=0.5, yalign=0.5),
                xysize=(1280, 720),
            ), None
        return Solid("#000000"), None

    _vn_fg_anim_cache = {}
    _vn_fg_transform_cache = {}

    def vn_make_fg_displayable(path):
        """Convierte una ruta FG (anim.json o imagen estática) en un Displayable."""
        if not path:
            return Null()
        if path.endswith("/anim.json") or path.endswith("\\anim.json"):
            cached = _vn_fg_anim_cache.get(path)
            if cached is not None:
                return cached
            import json
            with renpy.open_file(path) as f:
                meta = json.loads(f.read().decode("utf-8"))
            base_dir = path.rsplit("/", 1)[0]
            frames = meta.get("frames") or []
            durations = meta.get("durations") or []
            args = []
            for idx, fname in enumerate(frames):
                dur = float(durations[idx]) if idx < len(durations) else 0.1
                args.append("{}/{}".format(base_dir, fname))
                args.append(max(0.02, dur))
            disp = Animation(*args) if args else Null()
            _vn_fg_anim_cache[path] = disp
            return disp
        return path

    def _vn_fg_displayable(st, at, char_key):
        ## Preferencia "Mostrar personajes": con False no se renderiza ningún
        ## sprite fg (los `show fg ...` del guion siguen siendo inocuos).
        if not getattr(persistent, 'vn_show_fg', False):
            return Null(), None
        path = vn_resolve_render_path("fg", char_key)
        if path:
            if not renpy.predicting() and not getattr(store, 'main_menu', True):
                fn = getattr(store, 'vn_gallery_record_fg', None)
                if fn is not None:
                    fn(char_key)
            tr = _vn_fg_transform_cache.get(path)
            if tr is None:
                tr = Transform(vn_make_fg_displayable(path), ysize=620, fit="contain", xalign=0.5, yalign=1.0)
                _vn_fg_transform_cache[path] = tr
            return tr, None
        return Null(), None

## Fondo negro base y fondo del menú principal
image black = Solid('#000000')
image vn_main_menu_bg = DynamicDisplayable(_vn_main_menu_bg_displayable)

## Personajes foreground (18 sprites RGBA definidos en prompts.json)
image fg kazuki_moderno = DynamicDisplayable(_vn_fg_displayable, char_key='kazuki_moderno')
image fg eberardo = DynamicDisplayable(_vn_fg_displayable, char_key='eberardo')
image fg eberardo_poseido = DynamicDisplayable(_vn_fg_displayable, char_key='eberardo_poseido')
image fg vorgath = DynamicDisplayable(_vn_fg_displayable, char_key='vorgath')
image fg kazuki_en_vorgath = DynamicDisplayable(_vn_fg_displayable, char_key='kazuki_en_vorgath')
image fg sera = DynamicDisplayable(_vn_fg_displayable, char_key='sera')
image fg sera_demonio = DynamicDisplayable(_vn_fg_displayable, char_key='sera_demonio')
image fg elena = DynamicDisplayable(_vn_fg_displayable, char_key='elena')
image fg elena_adulta = DynamicDisplayable(_vn_fg_displayable, char_key='elena_adulta')
image fg mara = DynamicDisplayable(_vn_fg_displayable, char_key='mara')
image fg luz_simbolo = DynamicDisplayable(_vn_fg_displayable, char_key='luz_simbolo')
image fg ren = DynamicDisplayable(_vn_fg_displayable, char_key='ren')
image fg romelia = DynamicDisplayable(_vn_fg_displayable, char_key='romelia')
image fg varga = DynamicDisplayable(_vn_fg_displayable, char_key='varga')
image fg duran = DynamicDisplayable(_vn_fg_displayable, char_key='duran')
image fg gorza = DynamicDisplayable(_vn_fg_displayable, char_key='gorza')
image fg zarn = DynamicDisplayable(_vn_fg_displayable, char_key='zarn')
image fg anselmo = DynamicDisplayable(_vn_fg_displayable, char_key='anselmo')

## Escenas (222 fondos definidos en prompts.json)
image bg a0_e1_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a0-e1.1-s1-celda-numero-4')
image bg a0_e1_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a0-e1.2-s1-oficina-de-tramites')
image bg a0_e1_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a0-e1.3-s1-sala-de-visitas')
image bg a0_e1_4 = DynamicDisplayable(_vn_scene_displayable, scene_id='a0-e1.4-s1-las-ultimas-notas')
image bg a0_e2_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a0-e2.1-s1-tren-de-las-siete')
image bg a0_e2_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a0-e2.2-s1-la-detencion')
image bg a0_e2_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a0-e2.3-s1-sala-de-identificacion')
image bg a0_e2_4 = DynamicDisplayable(_vn_scene_displayable, scene_id='a0-e2.4-s1-meses-despues')
image bg a0_e3_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a0-e3.1-s1-corredor-de-la-muerte')
image bg a0_e3_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a0-e3.2-s1-la-sala')
image bg a0_e3_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a0-e3.3-s1-la-caida')
image bg a0_e4_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a0-e4.1-s1-quirofano-del-otro-mundo')
image bg a1_e1_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a1-e1.1-s1-orilla-del-camino')
image bg a1_e1_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a1-e1.2-s1-reflejos')
image bg a1_e1_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a1-e1.3-s1-primer-oficio')
image bg a1_e1_4 = DynamicDisplayable(_vn_scene_displayable, scene_id='a1-e1.4-s1-el-cura-que-cura')
image bg a1_e1_5 = DynamicDisplayable(_vn_scene_displayable, scene_id='a1-e1.5-s1-el-reflejo')
image bg a1_e2_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a1-e2.1-s1-agua-quieta')
image bg a1_e2_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a1-e2.2-s1-decision-inquilino')
image bg a1_e2_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a1-e2.3-s1-la-ropa-prestada')
image bg a1_e2_4 = DynamicDisplayable(_vn_scene_displayable, scene_id='a1-e2.4-s1-dialogo-con-el-inquilino')
image bg a1_e2_5 = DynamicDisplayable(_vn_scene_displayable, scene_id='a1-e2.5-s1-la-ermita')
image bg a1_e3_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a1-e3.1-s1-la-casa-del-cura')
image bg a1_e3_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a1-e3.2-s1-la-cena')
image bg a1_e3_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a1-e3.3-s1-primera-noche')
image bg a1_e3_4 = DynamicDisplayable(_vn_scene_displayable, scene_id='a1-e3.4-s1-confesion-a-mara')
image bg a1_e3_5 = DynamicDisplayable(_vn_scene_displayable, scene_id='a1-e3.5-s1-el-diario')
image bg a1_e4_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a1-e4.1-s1-reloj-de-arena')
image bg a1_e4_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a1-e4.2-s1-corte-a-negro')
image bg a1_e4_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a1-e4.3-s1-el-testimonio')
image bg a1_e4_4 = DynamicDisplayable(_vn_scene_displayable, scene_id='a1-e4.4-s1-decision-la-testigo')
image bg a1_e4_5 = DynamicDisplayable(_vn_scene_displayable, scene_id='a1-e4.5-s1-el-rehen')
image bg a1_e4_6 = DynamicDisplayable(_vn_scene_displayable, scene_id='a1-e4.6-s1-negar')
image bg a1_e5_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a1-e5.1-s1-la-campana')
image bg a1_e5_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a1-e5.2-s1-negociar-reflejos')
image bg a1_e5_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a1-e5.3-s1-la-puerta')
image bg a1_e6_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a1-e6.1-s1-decision-la-huida')
image bg a1_e6_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a1-e6.2-s1-el-valle')
image bg a1_e6_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a1-e6.3-s1-ventana-y-caballo')
image bg a1_e6_4 = DynamicDisplayable(_vn_scene_displayable, scene_id='a1-e6.4-s1-final-malo-confesion')
image bg a1_e6_5 = DynamicDisplayable(_vn_scene_displayable, scene_id='a1-e6.5-s1-final-malo-atrapado')
image bg a1_e6_6 = DynamicDisplayable(_vn_scene_displayable, scene_id='a1-e6.6-s1-final-malo-rehen')
image bg a2_e1_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e1.1-s1-huida-alba')
image bg a2_e1_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e1.2-s1-el-vado')
image bg a2_e1_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e1.3-s1-la-senal')
image bg a2_e1_4 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e1.4-s1-el-rio')
image bg a2_e1_5 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e1.5-s1-la-ermita')
image bg a2_e1_6 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e1.6-s1-el-valle-se-abre')
image bg a2_e2_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e2.1-s1-puerta-de-ashwick')
image bg a2_e2_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e2.2-s1-mercado-de-esclavos')
image bg a2_e2_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e2.3-s1-como-ganar-el-pasaje')
image bg a2_e2_4 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e2.4-s1-la-plaza')
image bg a2_e2_5 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e2.5-s1-corvin')
image bg a2_e2_6 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e2.6-s1-el-grifo-roto')
image bg a2_e2_7 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e2.7-s1-nombre-falso')
image bg a2_e3_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e3.1-s1-gremio-de-aventureros')
image bg a2_e3_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e3.2-s1-tablon-de-recompensas')
image bg a2_e3_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e3.3-s1-como-moverse')
image bg a2_e3_4 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e3.4-s1-quedarse')
image bg a2_e3_5 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e3.5-s1-corvin-opcion')
image bg a2_e3_6 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e3.6-s1-dagna')
image bg a2_e3_7 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e3.7-s1-calle-de-noche')
image bg a2_e4_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e4.1-s1-mercado-mediodia')
image bg a2_e4_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e4.2-s1-lo-que-se-despierta')
image bg a2_e4_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e4.3-s1-la-escapada')
image bg a2_e4_4 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e4.4-s1-devorar')
image bg a2_e4_5 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e4.5-s1-el-despues')
image bg a2_e5_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e5.1-s1-el-cuerpo-cambia')
image bg a2_e5_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e5.2-s1-oferta-del-noble')
image bg a2_e5_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e5.3-s1-el-precio')
image bg a2_e5_4 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e5.4-s1-la-campana')
image bg a2_e5_5 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e5.5-s1-el-robo')
image bg a2_e5_6 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e5.6-s1-el-camino')
image bg a2_e6_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e6.1-s1-puerta-sur')
image bg a2_e6_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e6.2-s1-final-malo-ashwick')
image bg a2_e6_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e6.3-s1-la-luna-nueva')
image bg a2_e6_4 = DynamicDisplayable(_vn_scene_displayable, scene_id='a2-e6.4-s1-puerto-ceniza')
image bg a3_e1_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a3-e1.1-s1-zanto')
image bg a3_e1_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a3-e1.2-s1-mercante-de-las-jaulas')
image bg a3_e1_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a3-e1.3-s1-el-cruce')
image bg a3_e1_4 = DynamicDisplayable(_vn_scene_displayable, scene_id='a3-e1.4-s1-puerto-viento')
image bg a3_e2_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a3-e2.1-s1-puente-del-canal')
image bg a3_e2_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a3-e2.2-s1-los-cazadores')
image bg a3_e2_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a3-e2.3-s1-orilla-del-puente')
image bg a3_e3_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a3-e3.1-s1-segundo-grupo')
image bg a3_e3_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a3-e3.2-s1-cae-del-puente')
image bg a3_e3_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a3-e3.3-s1-lo-que-se-rompe')
image bg a3_e4_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a3-e4.1-s1-el-campamento')
image bg a3_e4_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a3-e4.2-s1-casa-ventanas-tapiadas')
image bg a3_e4_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a3-e4.3-s1-el-sindrome')
image bg a3_e4_4a = DynamicDisplayable(_vn_scene_displayable, scene_id='a3-e4.4-s1-confesion')
image bg a3_e4_4b = DynamicDisplayable(_vn_scene_displayable, scene_id='a3-e4.4-s2-mentira')
image bg a3_e5_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a3-e5.1-s1-carretera-de-ceniza')
image bg a3_e5_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a3-e5.2-s1-aldea-migurd')
image bg a3_e5_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a3-e5.3-s1-ojos-demoniacos')
image bg a3_e5_4a = DynamicDisplayable(_vn_scene_displayable, scene_id='a3-e5.4-s1-kurasuma')
image bg a3_e5_4b = DynamicDisplayable(_vn_scene_displayable, scene_id='a3-e5.4-s2-bosque-petrificado')
image bg a3_e5_4c = DynamicDisplayable(_vn_scene_displayable, scene_id='a3-e5.4-s3-precio-del-ojo')
image bg a3_e6_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a3-e6.1-s1-la-presa')
image bg a3_e6_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a3-e6.2-s1-corazon-que-late')
image bg a3_e6_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a3-e6.3-s1-la-transformacion')
image bg a3_e6_4a = DynamicDisplayable(_vn_scene_displayable, scene_id='a3-e6.4-s1-negativa-de-sera')
image bg a3_e6_4b = DynamicDisplayable(_vn_scene_displayable, scene_id='a3-e6.4-s2-no-devorar')
image bg a3_e7_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a3-e7.1-s1-el-despertar')
image bg a3_e7_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a3-e7.2-s1-el-precio')
image bg a3_e7_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a3-e7.3-s1-la-separacion')
image bg a3_e7_4 = DynamicDisplayable(_vn_scene_displayable, scene_id='a3-e7.4-s1-final-malo-no-llega')
image bg a3_e7_5 = DynamicDisplayable(_vn_scene_displayable, scene_id='a3-e7.5-s1-cierre-ruta-oscura')
image bg a4_e1_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a4-e1.1-s1-llanuras-de-gaslow')
image bg a4_e1_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a4-e1.2-s1-campamento-arralla')
image bg a4_e1_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a4-e1.3-s1-el-duelo')
image bg a4_e1_4 = DynamicDisplayable(_vn_scene_displayable, scene_id='a4-e1.4-s1-banquete-del-corazon')
image bg a4_e1_5 = DynamicDisplayable(_vn_scene_displayable, scene_id='a4-e1.5-s1-la-escalada')
image bg a4_e1_6 = DynamicDisplayable(_vn_scene_displayable, scene_id='a4-e1.6-s1-peldano-dieciseis')
image bg a4_e2_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a4-e2.1-s1-carretera-de-ceniza-2')
image bg a4_e2_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a4-e2.2-s1-rikarisu')
image bg a4_e2_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a4-e2.3-s1-peticion-de-audiencia')
image bg a4_e3_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a4-e3.1-s1-salon-sin-techo')
image bg a4_e3_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a4-e3.2-s1-historias-inventadas')
image bg a4_e3_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a4-e3.3-s1-el-secreto')
image bg a4_e4_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a4-e4.1-s1-tres-fauces')
image bg a4_e4_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a4-e4.2-s1-banquete-luna-verde')
image bg a4_e4_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a4-e4.3-s1-trastienda-del-banquete')
image bg a4_e5_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a4-e5.1-s1-vorgath-se-duerme')
image bg a4_e5_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a4-e5.2-s1-el-golpe-que-no-basta')
image bg a4_e6_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a4-e6.1-s1-lo-que-hay-que-hacer')
image bg a4_e6_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a4-e6.2-s1-dos-almas')
image bg a4_e6_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a4-e6.3-s1-el-traje-nuevo')
image bg a4_e7_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a4-e7.1-s1-manana-del-trono')
image bg a4_e7_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a4-e7.2-s1-senora-de-la-maldad')
image bg a4_e7_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a4-e7.3-s1-ramas-y-finales')
image bg a5_e1_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a5-e1.1-s1-garganta-del-trono')
image bg a5_e1_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a5-e1.2-s1-sala-del-consejo')
image bg a5_e1_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a5-e1.3-s1-contabilidad-de-la-guerra')
image bg a5_e2_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a5-e2.1-s1-los-exploradores')
image bg a5_e2_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a5-e2.2-s1-el-ultimatum')
image bg a5_e2_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a5-e2.3-s1-trabajo')
image bg a5_e2_4 = DynamicDisplayable(_vn_scene_displayable, scene_id='a5-e2.4-s1-sacrificio')
image bg a5_e2_5 = DynamicDisplayable(_vn_scene_displayable, scene_id='a5-e2.5-s1-ejemplaridad')
image bg a5_e3_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a5-e3.1-s1-sala-de-los-vitrales')
image bg a5_e3_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a5-e3.2-s1-el-general-varga')
image bg a5_e3_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a5-e3.3-s1-cruzada-de-los-pobres')
image bg a5_e4_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a5-e4.1-s1-barco-de-romelia')
image bg a5_e4_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a5-e4.2-s1-encuentro-que-no-hay')
image bg a5_e4_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a5-e4.3-s1-el-libro-de-las-dos')
image bg a5_e5_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a5-e5.1-s1-brumalbajo-otra-vez')
image bg a5_e5_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a5-e5.2-s1-manana-de-la-batalla')
image bg a5_e5_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a5-e5.3-s1-las-once-horas')
image bg a5_e6_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a5-e6.1-s1-piedra-nieve')
image bg a5_e6_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a5-e6.2-s1-pacto-de-sangre')
image bg a5_e7_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a5-e7.1-s1-mapa-de-invierno')
image bg a6_e1_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6-e1.1-s1-palacio-de-asura')
image bg a6_e1_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6-e1.2-s1-discurso-que-no-hay')
image bg a6_e2_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6-e2.1-s1-cancilleria')
image bg a6_e2_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6-e2.2-s1-marca-de-sangre')
image bg a6_e2_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6-e2.3-s1-informe-de-sera')
image bg a6_e3_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6-e3.1-s1-archivo-de-la-resistencia')
image bg a6_e3_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6-e3.2-s1-conversacion-con-la-sombra')
image bg a6_e3_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6-e3.3-s1-carta-del-barco')
image bg a6_e4_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6-e4.1-s1-cuerpo-que-no-envejece')
image bg a6_e4_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6-e4.2-s1-destello-de-eberardo')
image bg a6_e4_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6-e4.3-s1-habitacion-de-sera')
image bg a6_e5_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6-e5.1-s1-escritorio-siglos-despues')
image bg a6_e5_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6-e5.2-s1-espejo-de-la-cancilleria')
image bg a6_e5_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6-e5.3-s1-las-notas')
image bg a6b_e1_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6b-e1.1-s1-plaza-catedral')
image bg a6b_e1_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6b-e1.2-s1-primer-circulo')
image bg a6b_e1_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6b-e1.3-s1-nino-del-circulo')
image bg a6b_e1_4 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6b-e1.4-s1-la-plaza-tarde')
image bg a6b_e2_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6b-e2.1-s1-cuartel-coalicion')
image bg a6b_e2_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6b-e2.2-s1-consejo-de-guerra')
image bg a6b_e2_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6b-e2.3-s1-estudio-de-la-sabia')
image bg a6b_e2_4 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6b-e2.4-s1-espejo-de-rikarisu')
image bg a6b_e3_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6b-e3.1-s1-campamento-de-la-condesa')
image bg a6b_e3_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6b-e3.2-s1-tarem-aldea-vacia')
image bg a6b_e3_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6b-e3.3-s1-desfiladero-espada-santa')
image bg a6b_e3_4 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6b-e3.4-s1-mina-del-crater')
image bg a6b_e4_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6b-e4.1-s1-corte-de-vorgath')
image bg a6b_e4_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6b-e4.2-s1-primer-salon')
image bg a6b_e4_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6b-e4.3-s1-altar-transposicion')
image bg a6b_e4_4 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6b-e4.4-s1-el-trono')
image bg a6b_e4_5 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6b-e4.5-s1-trono-la-pelea')
image bg a6b_e4_6 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6b-e4.6-s1-corte-despues')
image bg a6b_e5_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6b-e5.1-s1-tarem-seis-meses')
image bg a6b_e5_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6b-e5.2-s1-campo-de-las-lapidas')
image bg a6b_e5_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6b-e5.3-s1-la-puerta')
image bg a6b_e5_4 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6b-e5.4-s1-lo-que-queda')
image bg a6c_e1_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6c-e1.1-s1-campamento-del-heroe')
image bg a6c_e1_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6c-e1.2-s1-corte-rikarisu-noche')
image bg a6c_e1_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6c-e1.3-s1-paso-del-lamento')
image bg a6c_e1_4 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6c-e1.4-s1-el-campo-despues')
image bg a6c_e1_5 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6c-e1.5-s1-rikarisu-noticia')
image bg a6c_e2_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6c-e2.1-s1-campamento-humano')
image bg a6c_e2_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6c-e2.2-s1-decision-de-sera')
image bg a6c_e2_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6c-e2.3-s1-tienda-del-senor')
image bg a6c_e2_4 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6c-e2.4-s1-cuerpo-de-vorgath')
image bg a6c_e3_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6c-e3.1-s1-la-tienda-despacio')
image bg a6c_e3_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6c-e3.2-s1-el-llanto')
image bg a6c_e4_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6c-e4.1-s1-demonios-sin-senor')
image bg a6c_e4_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6c-e4.2-s1-los-humanos')
image bg a6c_e4_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6c-e4.3-s1-mesa-en-liria')
image bg a6c_e4_4 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6c-e4.4-s1-las-clausulas')
image bg a6c_e4_5 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6c-e4.5-s1-la-firma')
image bg a6c_e5_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a6c-e5.1-s1-epilogo')
image bg a7_e1_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a7-e1.1-s1-vestibulo-casa-liria')
image bg a7_e1_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a7-e1.2-s1-suelo-de-la-cocina')
image bg a7_e1_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a7-e1.3-s1-sotano-de-la-taberna')
image bg a7_e1_4 = DynamicDisplayable(_vn_scene_displayable, scene_id='a7-e1.4-s1-plaza-de-liria')
image bg a7_e2_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a7-e2.1-s1-plaza-ashwick')
image bg a7_e2_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a7-e2.2-s1-jaula-del-gremio')
image bg a7_e2_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a7-e2.3-s1-ejecucion-ashwick')
image bg a7_e3_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a7-e3.1-s1-camino-de-la-costa')
image bg a7_e3_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a7-e3.2-s1-barranco-seco')
image bg a7_e3_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a7-e3.3-s1-barranco-de-noche')
image bg a7_e4_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a7-e4.1-salon-crater')
image bg a7_e4_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a7-e4.2-s1-sala-de-debajo')
image bg a7_e4_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a7-e4.3-s1-borde-del-crater')
image bg a7_e5_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a7-e5.1-s1-campo-brumalbajo')
image bg a7_e5_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a7-e5.2-s1-tienda-varga')
image bg a7_e5_3 = DynamicDisplayable(_vn_scene_displayable, scene_id='a7-e5.3-s1-patio-fortaleza')
image bg a7_e6_1 = DynamicDisplayable(_vn_scene_displayable, scene_id='a7-e6.1-s1-entre-dos-cuerpos')
image bg a7_e6_2 = DynamicDisplayable(_vn_scene_displayable, scene_id='a7-e6.2-s1-cuerpo-en-el-suelo')
