"""Pruebas del lexer/parser del subconjunto Ren'Py."""

import pytest

from webexport import rpy_parse as P

SAMPLE = '''
## Comentario
default vn_x = "a"

label start:
    scene black
    $ vn_x = "b"
    $ save_name = _("Título")
    scene bg a0_e1_1 with fade
    show fg sera at left with dissolve
    show fg duran as fg_duran at right with dissolve
    hide fg_duran with dissolve
    "Narración con {i}cursiva{/i}."
    k "Hola."
    "Mujer" "¿Qué?"
    centered "{size=44}{b}Capítulo{/b}{/size}"
    pause 1.5
    menu:
        "¿Qué haces?"
        "Ir":
            $ vn_x = "ir"
        "Quedarse" if vn_x == "b":
            return "fin"
    if vn_x == "ir":
        jump fin
    elif vn_x == "otro":
        $ vn_x = "otro"
    else:
        return
    while vn_x:
        $ vn_x = None
    call arco_7("a7_e1_1")
    call screen vn_fin_menu
    return "fin"
'''


def test_parse_sample():
    labels = P.parse_labels(SAMPLE, "sample.rpy")
    assert [l.name for l in labels] == ["start"]
    lab = labels[0]
    assert lab.params == []
    ops = [s["op"] for s in lab.body]
    assert ops == [
        "scene", "py", "py", "scene", "show", "show", "hide", "say", "say", "say",
        "centered", "pause", "menu", "if", "while", "call", "fin", "return",
    ]
    scene = lab.body[3]
    assert scene["bg"] == "a0_e1_1" and scene["with"] == "fade"
    show = lab.body[5]
    assert show["fg"] == "duran" and show["tag"] == "fg_duran" and show["at"] == "right"
    hide = lab.body[6]
    assert hide["tag"] == "fg_duran"
    say = lab.body[8]
    assert say["who"] == ("c", "k") and say["text"] == "Hola."
    literal = lab.body[9]
    assert literal["who"] == ("n", "Mujer")
    menu = lab.body[12]
    assert len(menu["choices"]) == 2
    assert menu["pre"][0]["text"] == "¿Qué haces?"
    assert menu["choices"][1]["cond"] == 'vn_x == "b"'
    call = lab.body[15]
    assert call["label"] == "arco_7" and call["args"] == ['"a7_e1_1"']
    assert lab.body[16]["op"] == "fin"


def test_menu_with_say_caption():
    text = '''
label a1_e1_1:
    menu:
        kn "No hay una opción buena."
        "A":
            return
        "B":
            return
'''
    lab = P.parse_labels(text, "x.rpy")[0]
    menu = lab.body[0]
    assert menu["pre"][0]["who"] == ("c", "kn")
    assert len(menu["choices"]) == 2


def test_multiline_condition():
    text = '''
label arco_6:
    while vn_next_scene:
        if vn_next_scene == "a6_e1_1":
            return
        elif vn_next_scene in (
            "arco_0", "arco_1",
            "fin_historia",
        ):
            return vn_next_scene
        else:
            $ vn_next_scene = None
    return "fin_historia"
'''
    lab = P.parse_labels(text, "x.rpy")[0]
    cond = lab.body[0]["body"][0]["branches"][1]["cond"]
    assert '"fin_historia"' in cond and cond.startswith("vn_next_scene in")


def test_unsupported_syntax_fails():
    with pytest.raises(P.RpyError):
        P.parse_labels("label x:\n    play music \"a.ogg\"\n", "x.rpy")


def test_string_with_hash_is_not_comment():
    labels = P.parse_labels('label x:\n    k "No.{#eb_int}"\n', "x.rpy")
    assert labels[0].body[0]["text"] == "No.{#eb_int}"


def test_real_project(labels):
    assert len(labels) == 234
    names = {l.name for l in labels}
    assert {"start", "fin_novela", "arco_0", "arco_7"} <= names
    scenes = [n for n in names if n.startswith("a") and "_e" in n]
    assert len(scenes) == 222
    menus = sum(1 for l in labels for s in l.body if s["op"] == "menu")
    assert menus == 46
    for lab in labels:
        assert lab.body, lab.name


def test_defaults_only_from_story(game_defs):
    assert game_defs["defaults"]["vn_cuerpo"] == "kazuki"
    assert "current_scene" not in game_defs["defaults"]  # default de pantalla
    assert len(game_defs["characters"]) == 46
    assert game_defs["characters"]["kn"]["italic"] is True
    assert len(game_defs["scene_ids"]) == 222
    assert len(game_defs["bgm_catalog"]) == 48
    assert game_defs["bgm_by_scene"]["a0_e1_1"] == "bgm_a0_celda_y_tramites"
    assert game_defs["config"]["version"]
