"""py2js.py — Traducción de expresiones Python (subconjunto) a JavaScript.

Usa el parser real de Python (`ast`) sobre las expresiones del guion, así que
la precedencia y los paréntesis son correctos por construcción. El resultado se
compila en el navegador con `new Function`, recibiendo:

  L(nombre)        lectura de variable (parámetros del label, luego el store)
  S(nombre, valor) asignación (mismo ámbito dinámico que Ren'Py)
  T(texto)         traducción de una cadena (equivalente a _() / ___())
  RT               runtime (resetFlags, historyReset, …)

Sólo se aceptan los nodos que el guion usa realmente. Cualquier otra cosa
levanta Py2JsError con archivo y línea, para que nunca se genere JS incorrecto.
"""

from __future__ import annotations

import ast
import json


class Py2JsError(Exception):
    pass


def js_str(s: str) -> str:
    """Literal de cadena JS válido (JSON lo es, salvo U+2028/U+2029)."""
    return (
        json.dumps(s, ensure_ascii=False)
        .replace("\u2028", "\\u2028")
        .replace("\u2029", "\\u2029")
    )


class Emitter:
    def __init__(self, path: str, lineno: int, code: str):
        self.path, self.lineno, self.code = path, lineno, code

    def fail(self, msg: str):
        raise Py2JsError(f"{self.path}:{self.lineno}: {msg} — `{self.code}`")

    def expr(self, node) -> str:
        e = self.expr
        if isinstance(node, ast.Constant):
            v = node.value
            if v is True:
                return "true"
            if v is False:
                return "false"
            if v is None:
                return "null"
            if isinstance(v, str):
                return js_str(v)
            if isinstance(v, (int, float)):
                return repr(v)
            self.fail(f"constante no soportada: {type(v).__name__}")
        if isinstance(node, ast.Name):
            return f"L({js_str(node.id)})"
        if isinstance(node, ast.Attribute):
            # store.vn_x -> L("vn_x"); el resto de atributos sólo se usa en métodos.
            if isinstance(node.value, ast.Name) and node.value.id == "store":
                return f"L({js_str(node.attr)})"
            self.fail("atributo no soportado")
        if isinstance(node, ast.Tuple) or isinstance(node, ast.List):
            return "[" + ", ".join(e(x) for x in node.elts) + "]"
        if isinstance(node, ast.Compare):
            return self.compare(node)
        if isinstance(node, ast.BoolOp):
            op = " && " if isinstance(node.op, ast.And) else " || "
            return "(" + op.join(e(v) for v in node.values) + ")"
        if isinstance(node, ast.UnaryOp):
            if isinstance(node.op, ast.Not):
                return f"(!{e(node.operand)})"
            if isinstance(node.op, ast.USub):
                return f"(-{e(node.operand)})"
            self.fail("operador unario no soportado")
        if isinstance(node, ast.IfExp):
            return f"({e(node.test)} ? {e(node.body)} : {e(node.orelse)})"
        if isinstance(node, ast.Call):
            return self.call(node)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
            return f"({e(node.left)} + {e(node.right)})"
        self.fail(f"expresión no soportada: {type(node).__name__}")
        raise AssertionError

    def compare(self, node: ast.Compare) -> str:
        parts = []
        left = node.left
        for op, right in zip(node.ops, node.comparators):
            a, b = self.expr(left), self.expr(right)
            if isinstance(op, ast.Eq):
                parts.append(f"({a} === {b})")
            elif isinstance(op, ast.NotEq):
                parts.append(f"({a} !== {b})")
            elif isinstance(op, ast.Is):
                parts.append(f"({a} == null)" if isinstance(right, ast.Constant)
                             and right.value is None else f"({a} === {b})")
            elif isinstance(op, ast.IsNot):
                parts.append(f"({a} != null)" if isinstance(right, ast.Constant)
                             and right.value is None else f"({a} !== {b})")
            elif isinstance(op, ast.In):
                parts.append(f"{b}.includes({a})")
            elif isinstance(op, ast.NotIn):
                parts.append(f"!{b}.includes({a})")
            else:
                self.fail(f"comparación no soportada: {type(op).__name__}")
            left = right
        return "(" + " && ".join(parts) + ")"

    def call(self, node: ast.Call) -> str:
        if node.keywords:
            self.fail("argumentos por nombre no soportados")
        args = [self.expr(a) for a in node.args]
        fn = node.func
        if isinstance(fn, ast.Name):
            if fn.id in ("_", "___"):
                if len(args) != 1:
                    self.fail("_() con más de un argumento")
                return f"T({args[0]})"
            self.fail(f"función no soportada en expresión: {fn.id}")
        if isinstance(fn, ast.Attribute):
            obj = self.expr(fn.value)
            if fn.attr == "startswith":
                return f"{obj}.startsWith({', '.join(args)})"
            if fn.attr == "endswith":
                return f"{obj}.endsWith({', '.join(args)})"
            self.fail(f"método no soportado: {fn.attr}")
        self.fail("llamada no soportada")
        raise AssertionError


def expression(code: str, path: str, lineno: int) -> str:
    """Expresión Python → expresión JS."""
    em = Emitter(path, lineno, code)
    try:
        tree = ast.parse(code, mode="eval")
    except SyntaxError as exc:
        em.fail(f"Python inválido: {exc.msg}")
    return em.expr(tree.body)


def statement(code: str, path: str, lineno: int):
    """Sentencia `$ …` → (js, video_expr).

    `video_expr` no es None cuando la sentencia es `$ vn_play_cutscene(x)`:
    el guion la convierte en una sentencia de vídeo interactiva en lugar de JS.
    """
    em = Emitter(path, lineno, code)
    try:
        tree = ast.parse(code, mode="exec")
    except SyntaxError as exc:
        em.fail(f"Python inválido: {exc.msg}")
    if len(tree.body) != 1:
        em.fail("sentencias múltiples en $")
    node = tree.body[0]
    if isinstance(node, ast.Assign):
        if len(node.targets) != 1:
            em.fail("asignación múltiple")
        target = node.targets[0]
        if isinstance(target, ast.Name):
            name = target.id
        elif isinstance(target, ast.Attribute) and isinstance(target.value, ast.Name) \
                and target.value.id == "store":
            name = target.attr
        else:
            em.fail("destino de asignación no soportado")
            raise AssertionError
        return f"S({js_str(name)}, {em.expr(node.value)});", None
    if isinstance(node, ast.Expr) and isinstance(node.value, ast.Call):
        call = node.value
        if not isinstance(call.func, ast.Name):
            em.fail("llamada de método no soportada")
        name = call.func.id
        if call.keywords:
            em.fail("argumentos por nombre no soportados")
        args = [em.expr(a) for a in call.args]
        if name == "vn_play_cutscene":
            if len(args) != 1:
                em.fail("vn_play_cutscene espera un argumento")
            return None, args[0]
        known = {
            "reset_story_flags": "RT.resetFlags()",
            "vn_history_reset": "RT.historyReset()",
        }
        if name in known and not args:
            return known[name] + ";", None
        em.fail(f"función no soportada en $: {name}")
    em.fail(f"sentencia $ no soportada: {type(node).__name__}")
    raise AssertionError
