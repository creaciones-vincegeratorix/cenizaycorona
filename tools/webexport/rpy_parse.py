"""rpy_parse.py — Lexer y parser del subconjunto de Ren'Py que usa el guion.

No es un parser general de Ren'Py: cubre exactamente las construcciones que
aparecen en game/script.rpy y game/scripts/arco_*/. Cualquier otra sintaxis
levanta RpyError indicando archivo y línea, de modo que una novedad en el guion
no se traduce mal silenciosamente.

Construcciones admitidas:
  label X: / label X(param="…"):        labels (con parámetros opcionales)
  "…" / pj "…" / "Nombre" "…" / centered "…"   diálogo y tarjetas de capítulo
  scene black|bg X [with fade|dissolve]
  show fg X [as ALIAS] [at left|center|right] [with dissolve]
  hide fg X / hide ALIAS [with dissolve]
  menu: (título o diálogo previo, y opciones con "…" [if cond]:)
  if cond: / elif cond: / else: / while cond:
  call X / call X(args) / call screen vn_fin_menu
  jump X / return [expr] / pause N / $ python

Salida: lista de objetos Label con `body` (lista de dicts de sentencia).
Las expresiones se conservan como texto Python (py2js las traduce al empaquetar
y validate.py las evalúa directamente en el recorrido headless).
"""

from __future__ import annotations

import re
from dataclasses import dataclass


class RpyError(Exception):
    """Error de sintaxis Ren'Py no soportada (o malformada)."""

    def __init__(self, path: str, lineno: int, msg: str):
        self.path, self.lineno, self.msg = path, lineno, msg
        super().__init__(f"{path}:{lineno}: {msg}")


@dataclass
class Line:
    text: str
    indent: int
    lineno: int
    path: str


@dataclass
class Label:
    name: str
    params: list[tuple[str, str]]  # (nombre, expresión Python del valor por defecto)
    body: list
    path: str
    lineno: int
    order: int = 0


@dataclass
class Tok:
    kind: str  # 'str' | 'name' | 'num' | 'op'
    raw: str
    end: int = 0  # posición final en la línea (sólo se usa con strings)


OPEN = "([{"
CLOSE = ")]}"


def strip_comment(text: str) -> str:
    """Corta el comentario `#…` que esté fuera de literales de cadena."""
    return _scan(text, strip=True)


def _scan(text: str, strip: bool = False):
    """Recorre la línea respetando literales entre comillas.

    Con strip=True devuelve el texto sin el comentario final. Sin él devuelve la
    profundidad de paréntesis/corchetes/llaves al final (para continuar líneas).
    """
    depth = 0
    i, n = 0, len(text)
    while i < n:
        c = text[i]
        if c in "\"'":
            quote = c
            i += 1
            while i < n:
                if text[i] == "\\":
                    i += 2
                    continue
                if text[i] == quote:
                    i += 1
                    break
                i += 1
            continue
        if c == "#":
            return text[:i].rstrip() if strip else depth
        if c in OPEN:
            depth += 1
        elif c in CLOSE:
            depth -= 1
        i += 1
    return text if strip else depth


def lex(text: str, path: str) -> list[Line]:
    """Líneas lógicas: sin comentarios, sin blancas y uniendo continuaciones
    entre paréntesis (como el `elif … in (` multi-línea de arco_6)."""
    out: list[Line] = []
    buf: list[str] = []
    depth = 0
    indent = 0
    start = 0
    for lineno, raw in enumerate(text.splitlines(), 1):
        if "\t" in raw[: len(raw) - len(raw.lstrip())]:
            raise RpyError(path, lineno, "tabuladores en la indentación")
        line = strip_comment(raw.rstrip())
        if not line.strip():
            continue
        if not buf:
            indent = len(line) - len(line.lstrip(" "))
            start = lineno
        buf.append(line.strip())
        depth += _scan(line)
        if depth > 0:
            continue
        out.append(Line(" ".join(buf), indent, start, path))
        buf, depth = [], 0
    if buf:
        raise RpyError(path, start, "línea sin cerrar (paréntesis)")
    return out


def tokenize(text: str, path: str, lineno: int) -> list[Tok]:
    """Tokens del lenguaje de guion: cadenas, nombres, números y operadores."""
    toks: list[Tok] = []
    i, n = 0, len(text)
    while i < n:
        c = text[i]
        if c == " ":
            i += 1
            continue
        if c in "\"'":
            quote, j = c, i + 1
            raw: list[str] = []
            while j < n:
                if text[j] == "\\" and j + 1 < n:
                    raw.append(text[j : j + 2])
                    j += 2
                    continue
                if text[j] == quote:
                    break
                raw.append(text[j])
                j += 1
            if j >= n or text[j] != quote:
                raise RpyError(path, lineno, "cadena sin cerrar")
            toks.append(Tok("str", "".join(raw), j + 1))
            i = j + 1
            continue
        m = re.match(r"[A-Za-z_][A-Za-z0-9_]*", text[i:])
        if m:
            toks.append(Tok("name", m.group(0)))
            i += len(m.group(0))
            continue
        m = re.match(r"\d+(?:\.\d+)?", text[i:])
        if m:
            toks.append(Tok("num", m.group(0)))
            i += len(m.group(0))
            continue
        toks.append(Tok("op", c))
        i += 1
    return toks


RE_STR = r'"((?:[^"\\]|\\.)*)"'


def parse_label_header(ln: Line) -> tuple[str, list[tuple[str, str]]]:
    text = ln.text
    if not text.endswith(":"):
        raise RpyError(ln.path, ln.lineno, "label sin ':' final")
    text = text[:-1].strip()
    m = re.match(r"label\s+([A-Za-z_]\w*)\s*(?:\((.*)\))?\s*$", text)
    if not m:
        raise RpyError(ln.path, ln.lineno, f"label no soportado: {ln.text}")
    params: list[tuple[str, str]] = []
    if m.group(2) is not None and m.group(2).strip():
        for part in m.group(2).split(","):
            part = part.strip()
            if not part:
                continue
            if "=" not in part:
                raise RpyError(ln.path, ln.lineno, f"parámetro sin valor: {part}")
            name, expr = part.split("=", 1)
            params.append((name.strip(), expr.strip()))
    return m.group(1), params


def split_choice(text: str, path: str, lineno: int):
    """`"texto" [if cond]:` → (texto_crudo, condición_o_None)."""
    toks = tokenize(text, path, lineno)
    if not toks or toks[0].kind != "str":
        raise RpyError(path, lineno, f"se esperaba una cadena: {text}")
    raw, end = toks[0].raw, toks[0].end
    rest = text[end:].strip()
    if rest == ":":
        return raw, None
    if rest.startswith("if ") and rest.endswith(":"):
        return raw, rest[3:-1].strip()
    raise RpyError(path, lineno, f"opción de menú no soportada: {text}")


def transition(value: str, path: str, lineno: int):
    if value not in ("fade", "dissolve", "None"):
        raise RpyError(path, lineno, f"transición no soportada: {value}")
    return None if value == "None" else value


def parse_simple(ln: Line) -> dict:
    text = ln.text
    toks = tokenize(text, ln.path, ln.lineno)
    if not toks:
        raise RpyError(ln.path, ln.lineno, "sentencia vacía")
    first = toks[0]

    if first.kind == "name" and first.raw == "scene":
        idx = 1
        if idx < len(toks) and toks[idx].raw == "black":
            img = None
            idx += 1
        elif idx + 1 < len(toks) and toks[idx].raw == "bg":
            img = toks[idx + 1].raw
            idx += 2
        else:
            raise RpyError(ln.path, ln.lineno, f"scene no soportado: {text}")
        trans = None
        if idx < len(toks):
            if toks[idx].raw != "with" or idx + 1 >= len(toks):
                raise RpyError(ln.path, ln.lineno, f"scene con extras: {text}")
            trans = transition(toks[idx + 1].raw, ln.path, ln.lineno)
            idx += 2
        if idx != len(toks):
            raise RpyError(ln.path, ln.lineno, f"scene con extras: {text}")
        return {"op": "scene", "bg": img, "with": trans, "lineno": ln.lineno}

    if first.kind == "name" and first.raw == "show":
        if len(toks) < 3 or toks[1].raw != "fg":
            raise RpyError(ln.path, ln.lineno, f"show no soportado: {text}")
        char = toks[2].raw
        key = f"fg:{char}"
        at = "center"
        trans = None
        idx = 3
        while idx < len(toks):
            word = toks[idx].raw
            if word == "as":
                key = toks[idx + 1].raw
                idx += 2
            elif word == "at":
                at = toks[idx + 1].raw
                if at not in ("left", "center", "right"):
                    raise RpyError(ln.path, ln.lineno, f"posición no soportada: {at}")
                idx += 2
            elif word == "with":
                trans = transition(toks[idx + 1].raw, ln.path, ln.lineno)
                idx += 2
            else:
                raise RpyError(ln.path, ln.lineno, f"show con extras: {text}")
        return {"op": "show", "fg": char, "tag": key, "at": at, "with": trans,
                "lineno": ln.lineno}

    if first.kind == "name" and first.raw == "hide":
        if len(toks) < 2:
            raise RpyError(ln.path, ln.lineno, "hide sin imagen")
        idx = 1
        if toks[idx].raw == "fg":
            tag = f"fg:{toks[idx + 1].raw}"
            idx += 2
        else:
            tag = toks[idx].raw
            idx += 1
        trans = None
        if idx < len(toks):
            if toks[idx].raw != "with":
                raise RpyError(ln.path, ln.lineno, f"hide con extras: {text}")
            trans = transition(toks[idx + 1].raw, ln.path, ln.lineno)
            idx += 2
        if idx != len(toks):
            raise RpyError(ln.path, ln.lineno, f"hide con extras: {text}")
        return {"op": "hide", "tag": tag, "with": trans, "lineno": ln.lineno}

    if first.kind == "name" and first.raw == "call":
        rest = text[len("call") :].strip()
        if rest.startswith("screen "):
            name = rest[len("screen ") :].strip()
            if name != "vn_fin_menu":
                raise RpyError(ln.path, ln.lineno, f"pantalla no soportada: {name}")
            return {"op": "fin", "lineno": ln.lineno}
        m = re.match(r"([A-Za-z_]\w*)\s*(?:\((.*)\))?\s*$", rest)
        if not m:
            raise RpyError(ln.path, ln.lineno, f"call no soportado: {text}")
        args = []
        if m.group(2) is not None:
            args = [a.strip() for a in m.group(2).split(",") if a.strip()]
        return {"op": "call", "label": m.group(1), "args": args,
                "lineno": ln.lineno}

    if first.kind == "name" and first.raw == "jump":
        if len(toks) != 2:
            raise RpyError(ln.path, ln.lineno, f"jump no soportado: {text}")
        return {"op": "jump", "label": toks[1].raw, "lineno": ln.lineno}

    if first.kind == "name" and first.raw == "return":
        rest = text[len("return") :].strip()
        return {"op": "return", "expr": rest or None, "lineno": ln.lineno}

    if first.kind == "name" and first.raw == "pause":
        rest = text[len("pause") :].strip()
        if not re.fullmatch(r"\d+(?:\.\d+)?", rest):
            raise RpyError(ln.path, ln.lineno, f"pause no soportado: {text}")
        return {"op": "pause", "sec": float(rest), "lineno": ln.lineno}

    if first.kind == "op" and first.raw == "$":
        code = text[1:].strip()
        if not code:
            raise RpyError(ln.path, ln.lineno, "sentencia $ vacía")
        return {"op": "py", "code": code, "lineno": ln.lineno}

    if first.kind == "name" and first.raw == "centered":
        if len(toks) != 2 or toks[1].kind != "str":
            raise RpyError(ln.path, ln.lineno, f"centered no soportado: {text}")
        return {"op": "centered", "text": toks[1].raw, "lineno": ln.lineno}

    if first.kind == "str" and len(toks) == 1:
        return {"op": "say", "who": None, "text": first.raw, "lineno": ln.lineno}

    if first.kind == "name" and len(toks) == 2 and toks[1].kind == "str":
        return {"op": "say", "who": ("c", first.raw), "text": toks[1].raw,
                "lineno": ln.lineno}

    if first.kind == "str" and len(toks) == 2 and toks[1].kind == "str":
        return {"op": "say", "who": ("n", first.raw), "text": toks[1].raw,
                "lineno": ln.lineno}

    raise RpyError(ln.path, ln.lineno, f"sintaxis no soportada: {text[:120]}")


def parse_block(lines: list[Line], i: int, indent: int):
    stmts: list[dict] = []
    while i < len(lines):
        ln = lines[i]
        if ln.indent < indent:
            break
        if ln.indent > indent:
            raise RpyError(ln.path, ln.lineno, "indentación inesperada")
        text = ln.text
        if text == "menu:":
            stmt, i = parse_menu(lines, i + 1, indent + 4, ln)
            stmts.append(stmt)
            continue
        if text.startswith("if "):
            stmt, i = parse_if(lines, i, indent, ln)
            stmts.append(stmt)
            continue
        if text.startswith("while "):
            cond = text[len("while") :].strip()
            if not cond.endswith(":"):
                raise RpyError(ln.path, ln.lineno, f"while no soportado: {text}")
            body, i = parse_block(lines, i + 1, indent + 4)
            stmts.append({"op": "while", "cond": cond[:-1].strip(), "body": body,
                          "lineno": ln.lineno})
            continue
        if text.startswith("elif ") or text == "else:":
            raise RpyError(ln.path, ln.lineno, f"rama suelta: {text}")
        stmts.append(parse_simple(ln))
        i += 1
    return stmts, i


def parse_if(lines: list[Line], i: int, indent: int, ln: Line):
    branches = []
    lineno = ln.lineno
    while True:
        text = lines[i].text
        if text == "else:":
            cond = None
        else:
            cond = text.split(None, 1)[1].strip()
            if not cond.endswith(":"):
                raise RpyError(lines[i].path, lines[i].lineno, f"if no soportado: {text}")
            cond = cond[:-1].strip()
        body, i = parse_block(lines, i + 1, indent + 4)
        branches.append({"cond": cond, "body": body})
        if i < len(lines) and lines[i].indent == indent and (
            lines[i].text.startswith("elif ") or lines[i].text == "else:"
        ):
            continue
        break
    return {"op": "if", "branches": branches, "lineno": lineno}, i


def parse_menu(lines: list[Line], i: int, indent: int, ln: Line):
    pre: list[dict] = []
    choices: list[dict] = []
    while i < len(lines) and lines[i].indent == indent:
        cur = lines[i]
        text = cur.text
        toks = tokenize(text, cur.path, cur.lineno)
        is_choice = (
            toks
            and toks[0].kind == "str"
            and toks[-1].raw == ":"
            and text.rstrip().endswith(":")
        )
        if is_choice:
            raw, cond = split_choice(text, cur.path, cur.lineno)
            body, i = parse_block(lines, i + 1, indent + 4)
            choices.append({"op": "choice", "text": raw, "cond": cond, "body": body,
                            "lineno": cur.lineno})
        else:
            stmt = parse_simple(cur)
            if stmt["op"] not in ("say", "centered"):
                raise RpyError(cur.path, cur.lineno,
                               f"sólo se admite diálogo antes de las opciones: {text[:80]}")
            pre.append(stmt)
            i += 1
    if not choices:
        raise RpyError(ln.path, ln.lineno, "menú sin opciones")
    return {"op": "menu", "pre": pre, "choices": choices, "lineno": ln.lineno}, i


def parse_labels(text: str, path: str) -> list[Label]:
    lines = lex(text, path)
    labels: list[Label] = []
    i = 0
    while i < len(lines):
        ln = lines[i]
        if ln.indent == 0 and ln.text.startswith("label "):
            name, params = parse_label_header(ln)
            body, i = parse_block(lines, i + 1, 4)
            labels.append(Label(name, params, body, path, ln.lineno))
        else:
            i += 1
    return labels


def assign_ids(labels: list[Label]) -> None:
    """Identificador estable `label:línea` para cada sentencia y opción."""
    def walk(stmts, label):
        for st in stmts:
            st["id"] = f"{label}:{st['lineno']}"
            op = st["op"]
            if op in ("if",):
                for br in st["branches"]:
                    walk(br["body"], label)
            elif op in ("while",):
                walk(st["body"], label)
            elif op == "menu":
                for p in st["pre"]:
                    p["id"] = f"{label}:{p['lineno']}"
                for ch in st["choices"]:
                    ch["id"] = f"{label}:{ch['lineno']}"
                    walk(ch["body"], label)
    for lab in labels:
        walk(lab.body, lab.name)


def collect_assigned(labels: list[Label]) -> set[str]:
    """Nombres asignados en sentencias `$` (para inicializar el store)."""
    import ast as _ast

    names: set[str] = set()

    def walk(stmts):
        for st in stmts:
            op = st["op"]
            if op == "py":
                try:
                    tree = _ast.parse(st["code"], mode="exec")
                except SyntaxError as exc:
                    raise RpyError("?", st["lineno"], f"Python inválido: {exc}")
                for node in tree.body:
                    if isinstance(node, _ast.Assign):
                        for target in node.targets:
                            if isinstance(target, _ast.Name):
                                names.add(target.id)
                            elif isinstance(target, _ast.Attribute):
                                names.add(target.attr)
            elif op == "if":
                for br in st["branches"]:
                    walk(br["body"])
            elif op == "while":
                walk(st["body"])
            elif op == "menu":
                for ch in st["choices"]:
                    walk(ch["body"])

    for lab in labels:
        walk(lab.body)
    return names
