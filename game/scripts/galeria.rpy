################################################################################
## galeria.rpy — Galería de imágenes dividida por escena (desbloqueo en partida real).
##
## Sólo se muestran las imágenes de las escenas que el jugador ha visitado
## realmente durante la partida (`persistent.vn_seen_scenes` y
## `renpy.seen_image`). Al seleccionar una escena desbloqueada, se muestran las
## imágenes disponibles de esa escena (fondo en los modelos disponibles más los
## sprites FG vistos en esa escena en partida real).

default persistent.vn_seen_scenes = []
default persistent.vn_seen_scene_fgs = {}

init -7 python:

    ## Títulos de las 222 escenas (coinciden con los `save_name` ya traducidos
    ## en game/tl/{english,japanese}/scripts/arco_* y se traducen con `__()`).
    VN_SCENE_TITLES = {
        "a0_e1_1": "Arco 0 · Celda número 4",
        "a0_e1_2": "Arco 0 · La oficina de trámites",
        "a0_e1_3": "Arco 0 · Sala de visitas",
        "a0_e1_4": "Arco 0 · Las últimas notas",
        "a0_e2_1": "Arco 0 · El tren de las 7:42",
        "a0_e2_2": "Arco 0 · La detención",
        "a0_e2_3": "Arco 0 · Sala de identificación",
        "a0_e2_4": "Arco 0 · La soledad, meses después",
        "a0_e3_1": "Arco 0 · El corredor de la muerte",
        "a0_e3_2": "Arco 0 · La sala",
        "a0_e3_3": "Arco 0 · La caída",
        "a0_e4_1": "Arco 0 · El quirófano del otro mundo",
        "a1_e1_1": "Arco 1 · La orilla del camino",
        "a1_e1_2": "Arco 1 · Reflejos",
        "a1_e1_3": "Arco 1 · El primer oficio",
        "a1_e1_4": "Arco 1 · El cura que cura",
        "a1_e1_5": "Arco 1 · El reflejo",
        "a1_e2_1": "Arco 1 · El agua quieta",
        "a1_e2_2": "Arco 1 · El inquilino",
        "a1_e2_3": "Arco 1 · La ropa prestada",
        "a1_e2_4": "Arco 1 · Diálogo con el inquilino",
        "a1_e2_5": "Arco 1 · La ermita",
        "a1_e3_1": "Arco 1 · La casa del cura",
        "a1_e3_2": "Arco 1 · La cena",
        "a1_e3_3": "Arco 1 · La primera noche",
        "a1_e3_4": "Arco 1 · La confesión a Mara",
        "a1_e3_5": "Arco 1 · El diario",
        "a1_e4_1": "Arco 1 · El reloj de arena",
        "a1_e4_2": "Arco 1 · La noche del cuarto",
        "a1_e4_3": "Arco 1 · El testimonio",
        "a1_e4_4": "Arco 1 · La testigo",
        "a1_e4_5": "Arco 1 · El rehén",
        "a1_e4_6": "Arco 1 · Negar",
        "a1_e5_1": "Arco 1 · La campana",
        "a1_e5_2": "Arco 1 · Negociar con los reflejos",
        "a1_e5_3": "Arco 1 · La puerta",
        "a1_e6_1": "Arco 1 · La huida",
        "a1_e6_2": "Arco 1 · El valle",
        "a1_e6_3": "Arco 1 · La ventana y el caballo",
        "a1_e6_4": "Arco 1 · Final malo: La confesión",
        "a1_e6_5": "Arco 1 · Final malo: Atrapado en casa",
        "a1_e6_6": "Arco 1 · Final malo: El rehén",
        "a2_e1_1": "Arco 2 · La huida, alba",
        "a2_e1_2": "Arco 2 · El vado, decisión",
        "a2_e1_3": "Arco 2 · La señal",
        "a2_e1_4": "Arco 2 · El río",
        "a2_e1_5": "Arco 2 · La ermita",
        "a2_e1_6": "Arco 2 · El valle se abre",
        "a2_e2_1": "Arco 2 · La puerta de Ashwick, mediodía",
        "a2_e2_2": "Arco 2 · El mercado de esclavos",
        "a2_e2_3": "Arco 2 · Decisión: cómo ganar el pasaje",
        "a2_e2_4": "Arco 2 · La plaza, Opción A",
        "a2_e2_5": "Arco 2 · Corvin, Opción B",
        "a2_e2_6": "Arco 2 · El Grifo Roto, Opción C",
        "a2_e2_7": "Arco 2 · Convergencia: el nombre falso",
        "a2_e3_1": "Arco 2 · El gremio de aventureros",
        "a2_e3_2": "Arco 2 · El tablón de recompensas",
        "a2_e3_3": "Arco 2 · Decisión: cómo moverse en el gremio",
        "a2_e3_4": "Arco 2 · Quedarse, Opción A",
        "a2_e3_5": "Arco 2 · Corvin, Opción B",
        "a2_e3_6": "Arco 2 · Dagna, Opción C",
        "a2_e3_7": "Arco 2 · Cierre: la calle, de noche",
        "a2_e4_1": "Arco 2 · El mercado, mediodía",
        "a2_e4_2": "Arco 2 · Lo que se despierta",
        "a2_e4_3": "Arco 2 · Opción A: la escapada",
        "a2_e4_4": "Arco 2 · Opción B: Devorar",
        "a2_e4_5": "Arco 2 · Convergencia: el después",
        "a2_e5_1": "Arco 2 · El cuerpo cambia",
        "a2_e5_2": "Arco 2 · La oferta del noble",
        "a2_e5_3": "Arco 2 · Decisión: el precio",
        "a2_e5_4": "Arco 2 · Opción A: la campaña",
        "a2_e5_5": "Arco 2 · Opción B: el robo",
        "a2_e5_6": "Arco 2 · Opción C: el camino",
        "a2_e6_1": "Arco 2 · La puerta sur, la confianza",
        "a2_e6_2": "Arco 2 · FINAL MALO: Atrapado en Ashwick",
        "a2_e6_3": "Arco 2 · La luna nueva",
        "a2_e6_4": "Arco 2 · Puerto Ceniza",
        "a3_e1_1": "Arco 3 · Zanto, el muelle bajo la sal",
        "a3_e1_2": "Arco 3 · El mercante de las jaulas",
        "a3_e1_3": "Arco 3 · El cruce",
        "a3_e1_4": "Arco 3 · Puerto Viento",
        "a3_e2_1": "Arco 3 · El puente del canal",
        "a3_e2_2": "Arco 3 · Los cazadores",
        "a3_e2_3": "Arco 3 · La orilla del puente",
        "a3_e3_1": "Arco 3 · El segundo grupo",
        "a3_e3_2": "Arco 3 · La mujer que cae del puente",
        "a3_e3_3": "Arco 3 · Lo que se rompe",
        "a3_e4_1": "Arco 3 · El campamento",
        "a3_e4_2": "Arco 3 · La casa con las ventanas tapiadas",
        "a3_e4_3": "Arco 3 · El síndrome",
        "a3_e4_4a": "Arco 3 · La confesión",
        "a3_e4_4b": "Arco 3 · La mentira",
        "a3_e5_1": "Arco 3 · La carretera de ceniza",
        "a3_e5_2": "Arco 3 · Aldea Migurd",
        "a3_e5_3": "Arco 3 · Los Ojos Demoníacos",
        "a3_e5_4a": "Arco 3 · Kurasuma",
        "a3_e5_4b": "Arco 3 · El Bosque Petrificado",
        "a3_e5_4c": "Arco 3 · El precio del Ojo",
        "a3_e6_1": "Arco 3 · La presa",
        "a3_e6_2": "Arco 3 · El corazón que late",
        "a3_e6_3": "Arco 3 · La transformación",
        "a3_e6_4a": "Arco 3 · La negativa de Sera",
        "a3_e6_4b": "Arco 3 · No devorar",
        "a3_e7_1": "Arco 3 · El despertar",
        "a3_e7_2": "Arco 3 · El precio",
        "a3_e7_3": "Arco 3 · La separación",
        "a3_e7_4": "Arco 3 · Final Malo: Sera no llega a tiempo",
        "a3_e7_5": "Arco 3 · Cierre de la ruta oscura",
        "a4_e1_1": "Arco 4 · Llanuras de Gaslow",
        "a4_e1_2": "Arco 4 · El campamento Arralla",
        "a4_e1_3": "Arco 4 · El duelo",
        "a4_e1_4": "Arco 4 · El banquete del corazón",
        "a4_e1_5": "Arco 4 · La escalada",
        "a4_e1_6": "Arco 4 · El peldaño dieciséis",
        "a4_e2_1": "Arco 4 · La carretera de ceniza",
        "a4_e2_2": "Arco 4 · Rikarisu",
        "a4_e2_3": "Arco 4 · La petición de audiencia",
        "a4_e3_1": "Arco 4 · El salón sin techo",
        "a4_e3_2": "Arco 4 · Las historias inventadas",
        "a4_e3_3": "Arco 4 · El secreto",
        "a4_e4_1": "Arco 4 · Las tres fauces",
        "a4_e4_2": "Arco 4 · El banquete de la luna verde",
        "a4_e4_3": "Arco 4 · La trastienda del banquete",
        "a4_e5_1": "Arco 4 · Vorgath se duerme solo",
        "a4_e5_2": "Arco 4 · El golpe que no basta",
        "a4_e6_1": "Arco 4 · Lo que hay que hacer antes",
        "a4_e6_2": "Arco 4 · El sitio donde caben dos almas",
        "a4_e6_3": "Arco 4 · El traje nuevo",
        "a4_e7_1": "Arco 4 · La mañana del trono",
        "a4_e7_2": "Arco 4 · La señora de la maldad",
        "a4_e7_3": "Arco 4 · Los Amantes de Ceniza",
        "a5_e1_1": "Arco 5 · La garganta del trono",
        "a5_e1_2": "Arco 5 · La sala del consejo",
        "a5_e1_3": "Arco 5 · La contabilidad de la guerra",
        "a5_e2_1": "Arco 5 · Los exploradores",
        "a5_e2_2": "Arco 5 · El ultimátum",
        "a5_e2_3": "Arco 5 · Torrava: trabajo",
        "a5_e2_4": "Arco 5 · Torrava: sacrificio",
        "a5_e2_5": "Arco 5 · Torrava: ejemplaridad",
        "a5_e3_1": "Arco 5 · La sala de los vitrales",
        "a5_e3_2": "Arco 5 · El general Varga",
        "a5_e3_3": "Arco 5 · La cruzada de los pobres",
        "a5_e4_1": "Arco 5 · El barco de Romelia",
        "a5_e4_2": "Arco 5 · El encuentro que no hay",
        "a5_e4_3": "Arco 5 · El libro de las dos",
        "a5_e5_1": "Arco 5 · Brumalbajo, otra vez",
        "a5_e5_2": "Arco 5 · La mañana de la batalla",
        "a5_e5_3": "Arco 5 · Las once horas",
        "a5_e6_1": "Arco 5 · Piedra Nieve",
        "a5_e6_2": "Arco 5 · El pacto de sangre",
        "a5_e7_1": "Arco 5 · El mapa de invierno",
        "a6_e1_1": "Arco 6 · Palacio de Asura, salón del trono",
        "a6_e1_2": "Arco 6 · El discurso que no hay",
        "a6_e2_1": "Arco 6 · Cancillería de la Ceniza",
        "a6_e2_2": "Arco 6 · La marca de sangre",
        "a6_e2_3": "Arco 6 · El informe de Sera",
        "a6_e3_1": "Arco 6 · El archivo de la resistencia",
        "a6_e3_2": "Arco 6 · La conversación con la sombra",
        "a6_e3_3": "Arco 6 · La carta del barco",
        "a6_e4_1": "Arco 6 · El cuerpo que no envejece",
        "a6_e4_2": "Arco 6 · El destello de Eberardo",
        "a6_e4_3": "Arco 6 · La habitación de Sera",
        "a6_e5_1": "Arco 6 · El escritorio, siglos después",
        "a6_e5_2": "Arco 6 · El espejo de la Cancillería",
        "a6_e5_3": "Arco 6 · Las notas",
        "a6b_e1_1": "Arco 6b · Plaza de la Catedral",
        "a6b_e1_2": "Arco 6b · El primer círculo",
        "a6b_e1_3": "Arco 6b · El niño del círculo",
        "a6b_e1_4": "Arco 6b · La plaza, tarde",
        "a6b_e2_1": "Arco 6b · Cuartel de la Coalición",
        "a6b_e2_2": "Arco 6b · El consejo de guerra",
        "a6b_e2_3": "Arco 6b · El estudio de la sabia",
        "a6b_e2_4": "Arco 6b · El espejo de Rikarisu",
        "a6b_e3_1": "Arco 6b · El campamento de la Condesa",
        "a6b_e3_2": "Arco 6b · Tarem, la aldea vacía",
        "a6b_e3_3": "Arco 6b · El desfiladero de la Espada Santa",
        "a6b_e3_4": "Arco 6b · La mina del cráter",
        "a6b_e4_1": "Arco 6b · La corte de Vorgath",
        "a6b_e4_2": "Arco 6b · El primer salón",
        "a6b_e4_3": "Arco 6b · El altar de la transposición",
        "a6b_e4_4": "Arco 6b · El trono",
        "a6b_e4_5": "Arco 6b · El trono, la pelea",
        "a6b_e4_6": "Arco 6b · La corte, después",
        "a6b_e5_1": "Arco 6b · Tarem, seis meses después",
        "a6b_e5_2": "Arco 6b · El campo de las lápidas",
        "a6b_e5_3": "Arco 6b · La puerta",
        "a6b_e5_4": "Arco 6b · Lo que queda",
        "a6c_e1_1": "Arco 6c · El campamento del héroe",
        "a6c_e1_2": "Arco 6c · La corte de Rikarisu",
        "a6c_e1_3": "Arco 6c · El Paso del Lamento",
        "a6c_e1_4": "Arco 6c · El campo, después",
        "a6c_e1_5": "Arco 6c · Rikarisu, la noticia",
        "a6c_e2_1": "Arco 6c · El campamento humano",
        "a6c_e2_2": "Arco 6c · La decisión de Sera",
        "a6c_e2_3": "Arco 6c · La tienda del Señor",
        "a6c_e2_4": "Arco 6c · El cuerpo de Vorgath",
        "a6c_e3_1": "Arco 6c · La tienda, despacio",
        "a6c_e3_2": "Arco 6c · El llanto",
        "a6c_e4_1": "Arco 6c · Los demonios sin Señor",
        "a6c_e4_2": "Arco 6c · Los humanos",
        "a6c_e4_3": "Arco 6c · La mesa en Liria",
        "a6c_e4_4": "Arco 6c · Las cláusulas",
        "a6c_e4_5": "Arco 6c · La firma",
        "a6c_e5_1": "Arco 6c · La que firma",
        "a7_e1_1": "Final Malo 1 · Vestíbulo de Liria",
        "a7_e1_2": "Final Malo 1 · Suelo de la cocina",
        "a7_e1_3": "Final Malo 1 · Sótano de la taberna",
        "a7_e1_4": "Final Malo 1 · Plaza de Liria",
        "a7_e2_1": "Final Malo 2 · Plaza de Ashwick",
        "a7_e2_2": "Final Malo 2 · Jaula del gremio",
        "a7_e2_3": "Final Malo 2 · Ejecución en Ashwick",
        "a7_e3_1": "Final Malo 3 · Camino de la costa",
        "a7_e3_2": "Final Malo 3 · El barranco seco",
        "a7_e3_3": "Final Malo 3 · El barranco, de noche",
        "a7_e4_1": "Final Malo 4 · Salón del cráter",
        "a7_e4_2": "Final Malo 4 · La sala de debajo",
        "a7_e4_3": "Final Malo 4 · El borde del cráter",
        "a7_e5_1": "Final Malo 5 · Valle de Brumalbajo",
        "a7_e5_2": "Final Malo 5 · Tienda del general Varga",
        "a7_e5_3": "Final Malo 5 · Patio de la fortaleza",
        "a7_e6_1": "Final Malo 6 · Entre dos cuerpos",
        "a7_e6_2": "Final Malo 6 · El cuerpo en el cráter",
    }

    ## Nombres de personajes FG (reutilizan las traducciones de personajes.rpy).
    VN_FG_CHAR_NAMES = {
        "kazuki_moderno": "Kazuki",
        "eberardo": "Eberardo",
        "eberardo_poseido": "Kazuki (Eberardo)",
        "vorgath": "Vorgath",
        "kazuki_en_vorgath": "Kazuki (Vorgath)",
        "sera": "Sera",
        "sera_demonio": "Sera",
        "elena": "Elena",
        "elena_adulta": "Elena",
        "mara": "Mara",
        "luz_simbolo": "Luz",
        "ren": "Ren",
        "romelia": "Romelia",
        "varga": "General Varga",
        "duran": "Duran",
        "gorza": "Gorza",
        "zarn": "Zarn",
        "anselmo": "Padre Anselmo",
    }

    ## Agrupación canónica de claves de escena por arco.
    VN_GALLERY_SCENES_BY_ARC = {}
    for _sk in VN_SCENE_IDS:
        _arc = _sk.split("_", 1)[0][1:]
        VN_GALLERY_SCENES_BY_ARC.setdefault(_arc, []).append(_sk)

    def vn_gallery_arcs():
        return [
            ("0",  _("Arco 0")),
            ("1",  _("Arco 1")),
            ("2",  _("Arco 2")),
            ("3",  _("Arco 3")),
            ("4",  _("Arco 4")),
            ("5",  _("Arco 5")),
            ("6",  _("Arco 6")),
            ("6b", _("Arco 6b")),
            ("6c", _("Arco 6c")),
            ("7",  _("Arco 7")),
        ]

    def vn_gallery_record_scene(scene_key):
        """Registra una escena vista en partida real (nunca en menú ni predicción)."""
        if getattr(store, "main_menu", True) or renpy.predicting():
            return
        if scene_key not in VN_SCENE_IDS:
            return
        seen = persistent.vn_seen_scenes
        if seen is None:
            seen = []
            persistent.vn_seen_scenes = seen
        if scene_key not in seen:
            seen.append(scene_key)
            renpy.save_persistent()

    def vn_gallery_record_fg(char_key):
        """Registra un sprite FG visto en partida real dentro de la escena actual."""
        if getattr(store, "main_menu", True) or renpy.predicting():
            return
        scene_key = getattr(store, "vn_current_scene_key", None)
        if not scene_key or scene_key not in VN_SCENE_IDS:
            return
        fgs = persistent.vn_seen_scene_fgs
        if fgs is None:
            fgs = {}
            persistent.vn_seen_scene_fgs = fgs
        lst = fgs.setdefault(scene_key, [])
        if char_key not in lst:
            lst.append(char_key)
            renpy.save_persistent()

    def vn_gallery_is_scene_seen(scene_key):
        """True si la escena fue vista en partida real."""
        seen = persistent.vn_seen_scenes or ()
        if scene_key in seen:
            return True
        return renpy.seen_image(("bg", scene_key))

    def vn_gallery_scene_title(scene_key):
        raw = VN_SCENE_TITLES.get(scene_key, scene_key)
        return __(raw)

    def vn_gallery_scene_short_title(scene_key):
        full = vn_gallery_scene_title(scene_key)
        if " · " in full:
            return full.split(" · ", 1)[1]
        return full

    def vn_gallery_scene_entries(scene_key):
        """Lista de imágenes disponibles para una escena desbloqueada:
        [(kind, key, path, label), ...].
        Incluye los renders disponibles de la escena en orden de prioridad
        (conjunto activo primero, luego nanobanana -> minimax -> qwen v1..v3)
        y los sprites FG vistos en esa escena durante la partida."""
        entries = []
        scene_id = VN_SCENE_IDS.get(scene_key)
        if scene_id:
            seen_paths = set()
            for set_key in vn_fallback_chain():
                path = vn_resolve_direct_render_path("scene", scene_id, set_key)
                if path and path not in seen_paths:
                    seen_paths.add(path)
                    label = VN_IMAGE_SET_LABELS.get(set_key, set_key)
                    entries.append(("scene", set_key, path, label))

        fg_map = persistent.vn_seen_scene_fgs or {}
        for char_key in fg_map.get(scene_key, ()):
            path, set_key = vn_resolve_render_with_set("fg", char_key, fallback=True)
            if path:
                cname = __(VN_FG_CHAR_NAMES.get(char_key, char_key))
                slabel = VN_IMAGE_SET_LABELS.get(set_key, set_key)
                entries.append(("fg", char_key, path, "{} ({})".format(cname, slabel)))
        return entries

    def vn_gallery_scene_thumb(scene_key):
        scene_id = VN_SCENE_IDS.get(scene_key)
        if not scene_id:
            return None
        return vn_resolve_render_path("scene", scene_id, fallback=True)

    def vn_gallery_unlocked_in_arc(arc_id):
        scenes = VN_GALLERY_SCENES_BY_ARC.get(arc_id, ())
        return [sk for sk in scenes if vn_gallery_is_scene_seen(sk)]

    def vn_gallery_total_unlocked():
        return sum(1 for sk in VN_SCENE_IDS if vn_gallery_is_scene_seen(sk))

    def vn_gallery_adjacent_scene(scene_key, arc_id, delta):
        unlocked = vn_gallery_unlocked_in_arc(arc_id)
        if not unlocked:
            return scene_key
        if scene_key in unlocked:
            idx = (unlocked.index(scene_key) + delta) % len(unlocked)
            return unlocked[idx]
        return unlocked[0]


screen gallery():

    tag menu

    default selected_arc = "0"

    use game_menu(_("Galería")):

        vbox:
            spacing 10
            xfill True
            yfill True

            $ _total_seen = vn_gallery_total_unlocked()
            $ _total_all = len(VN_SCENE_IDS)
            text _("Escenas desbloqueadas en partida: [_total_seen] / [_total_all]"):
                style "pref_note"

            ## Selector de arco
            hbox:
                spacing 6
                box_wrap True

                for arc_id, arc_label in vn_gallery_arcs():
                    $ _arc_all = len(VN_GALLERY_SCENES_BY_ARC.get(arc_id, ()))
                    $ _arc_seen = len(vn_gallery_unlocked_in_arc(arc_id))
                    textbutton ("{} ({}/{})".format(arc_label, _arc_seen, _arc_all)):
                        style "gallery_tab_button"
                        text_style "gallery_tab_button_text"
                        action SetScreenVariable("selected_arc", arc_id)
                        selected (selected_arc == arc_id)

            ## Cuadrícula de escenas del arco seleccionado
            viewport:
                scrollbars "vertical"
                mousewheel True
                draggable True
                xfill True
                yfill True

                $ _arc_scenes = VN_GALLERY_SCENES_BY_ARC.get(selected_arc, ())
                $ _cols = 3
                $ _rows = (len(_arc_scenes) + _cols - 1) // _cols

                grid _cols _rows:
                    spacing 12
                    xalign 0.5

                    for _sk in _arc_scenes:
                        $ _seen = vn_gallery_is_scene_seen(_sk)
                        $ _thumb = vn_gallery_scene_thumb(_sk) if _seen else None

                        if _seen:
                            button:
                                style "gallery_card_button"
                                action Show("vn_gallery_viewer", scene_key=_sk, arc_id=selected_arc)

                                vbox:
                                    spacing 6
                                    xfill True
                                    yfill True

                                    frame:
                                        background '#000000'
                                        xsize 240
                                        ysize 135
                                        xalign 0.5
                                        padding (0, 0)

                                        if _thumb:
                                            add Transform(_thumb, xysize=(240, 135), fit="contain", xalign=0.5, yalign=0.5)
                                        else:
                                            text _("Sin render disponible"):
                                                style "gallery_card_locked"

                                    text vn_gallery_scene_short_title(_sk):
                                        style "gallery_card_title"
                        else:
                            button:
                                style "gallery_card_button"
                                sensitive False
                                action NullAction()

                                vbox:
                                    spacing 6
                                    xfill True
                                    yfill True

                                    frame:
                                        background '#09090d'
                                        xsize 240
                                        ysize 135
                                        xalign 0.5
                                        padding (0, 0)

                                        text "???":
                                            style "gallery_card_locked"

                                    text _("Escena bloqueada"):
                                        style "gallery_card_locked"

                    for _pad in range(_cols * _rows - len(_arc_scenes)):
                        null


screen vn_gallery_viewer(scene_key, arc_id="0"):

    modal True
    zorder 200

    default current_scene = scene_key
    default item_idx = 0
    default show_hud = True

    $ _entries = vn_gallery_scene_entries(current_scene)
    $ _count = len(_entries)
    $ _safe_idx = item_idx if _count and 0 <= item_idx < _count else 0
    $ _unlocked = vn_gallery_unlocked_in_arc(arc_id)

    add Solid("#000000f5")

    ## Imagen principal (clic alterna la visibilidad de la barra de controles)
    button:
        xfill True
        yfill True
        background None
        action ToggleScreenVariable("show_hud")

        if _count:
            $ _kind, _key, _path, _label = _entries[_safe_idx]
            if _kind == "fg":
                add Transform(vn_make_fg_displayable(_path), xysize=(1280, 620), fit="contain", xalign=0.5, yalign=0.5)
            else:
                add Transform(_path, xysize=(1280, 720), fit="contain", xalign=0.5, yalign=0.5)
        else:
            text _("Esta escena aún no tiene imágenes renderizadas."):
                style "pref_text"
                align (0.5, 0.5)

    if show_hud:
        ## Barra superior
        frame:
            style "gallery_hud_frame"
            yalign 0.0

            hbox:
                xfill True
                yalign 0.5

                vbox:
                    spacing 2

                    text vn_gallery_scene_title(current_scene):
                        style "bgm_now_title"

                    if _count:
                        $ _cur_label = _entries[_safe_idx][3]
                        text ("{}  ({}/{})".format(_cur_label, _safe_idx + 1, _count)):
                            style "pref_note"

                textbutton _("Cerrar"):
                    style "gallery_tab_button"
                    text_style "gallery_tab_button_text"
                    xalign 1.0
                    yalign 0.5
                    action Hide("vn_gallery_viewer")

        ## Barra inferior: variantes de imagen + navegación entre escenas desbloqueadas
        frame:
            style "gallery_hud_frame"
            yalign 1.0

            vbox:
                spacing 8
                xfill True

                if _count > 1:
                    hbox:
                        spacing 8
                        xalign 0.5
                        box_wrap True

                        for _i, (_ek, _ev, _ep, _el) in enumerate(_entries):
                            textbutton _el:
                                style "gallery_tab_button"
                                text_style "gallery_tab_button_text"
                                selected (_i == _safe_idx)
                                action SetScreenVariable("item_idx", _i)

                hbox:
                    spacing 16
                    xalign 0.5

                    if len(_unlocked) > 1:
                        textbutton _("Escena anterior"):
                            style "gallery_tab_button"
                            text_style "gallery_tab_button_text"
                            action [
                                SetScreenVariable("current_scene", vn_gallery_adjacent_scene(current_scene, arc_id, -1)),
                                SetScreenVariable("item_idx", 0),
                            ]

                    if _count > 1:
                        textbutton _("< Imagen"):
                            style "gallery_tab_button"
                            text_style "gallery_tab_button_text"
                            action SetScreenVariable("item_idx", (_safe_idx - 1) % _count)

                        textbutton _("Imagen >"):
                            style "gallery_tab_button"
                            text_style "gallery_tab_button_text"
                            action SetScreenVariable("item_idx", (_safe_idx + 1) % _count)

                    if len(_unlocked) > 1:
                        textbutton _("Escena siguiente"):
                            style "gallery_tab_button"
                            text_style "gallery_tab_button_text"
                            action [
                                SetScreenVariable("current_scene", vn_gallery_adjacent_scene(current_scene, arc_id, 1)),
                                SetScreenVariable("item_idx", 0),
                            ]

    key "K_ESCAPE" action Hide("vn_gallery_viewer")
    key "game_menu" action Hide("vn_gallery_viewer")
