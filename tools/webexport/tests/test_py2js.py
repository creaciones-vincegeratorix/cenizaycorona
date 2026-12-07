"""Pruebas de la traducción Python → JS (y de su semántica, si hay node)."""

import json
import shutil
import subprocess

import pytest

from webexport.py2js import expression, statement

NODE = shutil.which("node")


def js(expr):
    return expression(expr, "test.rpy", 1)


def test_literals_and_names():
    assert js('True') == "true"
    assert js('False') == "false"
    assert js('None') == "null"
    assert js('"abc"') == '"abc"'
    assert js('vn_next_arc') == 'L("vn_next_arc")'


def test_comparisons():
    assert js('vn_next_arc == "arco_0"') == '((L("vn_next_arc") === "arco_0"))'
    assert js('_return is None') == '((L("_return") == null))'
    assert js('_return is not None') == '((L("_return") != null))'


def test_boolean_precedence():
    # En Python `not a or not b` es `(!a) || (!b)`.
    assert js('not a or not b') == '((!L("a")) || (!L("b")))'
    assert js('a and b') == '(L("a") && L("b"))'


def test_membership_and_startswith():
    assert js('x in ("a", "b")') == '(["a", "b"].includes(L("x")))'
    assert js('_return.startswith("arco_")') == 'L("_return").startsWith("arco_")'


def test_conditional_and_or():
    assert js('_return or "a2_e2_7"') == '(L("_return") || "a2_e2_7")'
    assert js('_return if _return is not None else "a1_e4_1"') == \
        '(((L("_return") != null)) ? L("_return") : "a1_e4_1")'
    assert js('_return if _return else "a5_e3_1"') == '(L("_return") ? L("_return") : "a5_e3_1")'


def test_translation_call():
    assert js('save_name') == 'L("save_name")'
    assert js('_("Arco 0 · Celda número 4")') == 'T("Arco 0 · Celda número 4")'
    assert js('___("Texto")') == 'T("Texto")'


def test_statements():
    assert statement('vn_nota_celda = "lista"', "t", 1) == ('S("vn_nota_celda", "lista");', None)
    assert statement('vn_confeso_mara = True', "t", 1) == ('S("vn_confeso_mara", true);', None)
    assert statement('store.vn_cuerpo = "kazuki"', "t", 1) == ('S("vn_cuerpo", "kazuki");', None)
    assert statement('reset_story_flags()', "t", 1) == ("RT.resetFlags();", None)
    assert statement('vn_history_reset()', "t", 1) == ("RT.historyReset();", None)
    js_out, video = statement('vn_play_cutscene("vid_00_intro")', "t", 1)
    assert js_out is None and video == '"vid_00_intro"'
    js_out, video = statement('vn_play_cutscene(vn_final_video)', "t", 1)
    assert video == 'L("vn_final_video")'


def test_unsupported_raises():
    from webexport.py2js import Py2JsError
    with pytest.raises(Py2JsError):
        js('x + 1 if y else [i for i in range(3)]')
    with pytest.raises(Py2JsError):
        statement('import os', "t", 1)
    with pytest.raises(Py2JsError):
        statement('print("hola")', "t", 1)


@pytest.mark.skipif(NODE is None, reason="node no disponible")
def test_js_semantics_with_node():
    """Evalúa el JS generado con node y comprueba el resultado esperado."""
    cases = [
        ('_return if _return is not None else "a1_e4_1"', {}, "a1_e4_1"),
        ('_return if _return is not None else "a1_e4_1"', {"_return": "a1_e2_1"}, "a1_e2_1"),
        ('_return or "a2_e2_7"', {"_return": None}, "a2_e2_7"),
        ('_return or "a2_e2_7"', {"_return": ""}, "a2_e2_7"),
        ('_return or "a2_e2_7"', {"_return": "x"}, "x"),
        ('_return == "fin_historia" or _return.startswith("arco_")', {"_return": "arco_3"}, True),
        ('_return == "fin_historia" or _return.startswith("arco_")', {"_return": "fin"}, False),
        ('not a or not b', {"a": True, "b": True}, False),
        ('not a or not b', {"a": True, "b": False}, True),
        ('a and b', {"a": True, "b": True}, True),
        ('x in ("a", "b")', {"x": "b"}, True),
        ('x in ("a", "b")', {"x": "c"}, False),
        ('x == "s"', {"x": "s"}, True),
        ('x == "s"', {"x": 1}, False),
    ]
    program = ["const store = " + json.dumps({}) + ";",
               "const L = (n) => (n in VARS ? VARS[n] : undefined);",
               "const S = (n, v) => { VARS[n] = v; };",
               "const T = (s) => s;", "const RT = {};", "const out = [];"]
    for i, (py, variables, expected) in enumerate(cases):
        program.append(f"VARS = {json.dumps(variables)};")
        program.append(f"out.push([{i}, {expression(py, 't', 1)}]);")
    program.append("console.log(JSON.stringify(out));")
    program.insert(0, "let VARS = {};")
    res = subprocess.run([NODE, "-e", "\n".join(program)], capture_output=True, text=True)
    assert res.returncode == 0, res.stderr
    results = json.loads(res.stdout)
    for (py, _vars, expected), (idx, value) in zip(cases, results):
        assert value == expected, f"{py}: {value!r} != {expected!r}"
