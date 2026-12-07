"""validate.py — Verificación del guion convertido.

1) Estática: sintaxis soportada (lo hace el parser), destinos de call/jump,
   imágenes/pistas/vídeos existentes y cobertura de traducciones.
2) Recorrido headless: un intérprete en Python ejecuta el IR (las condiciones
   son Python real, así que el resultado es el mismo que en Ren'Py) y juega el
   guion una y otra vez eligiendo opciones hasta cubrir todas las sentencias.
   Sirve para detectar ramas muertas, labels inalcanzables y finales rotos antes
   de abrir un navegador.
"""

from __future__ import annotations

import ast
import random
import re
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

from .rpy_parse import Label


class ValidateError(Exception):
    pass


# --------------------------------------------------------------------------
# Comprobaciones estáticas
# --------------------------------------------------------------------------

RE_T_CALL = re.compile(r'\bT\(\s*"((?:[^"\\]|\\.)*)"')


def runtime_strings(web_root: Path) -> dict[str, str]:
    """Cadenas T("…") del motor web, con el archivo donde aparecen."""
    out: dict[str, str] = {}
    for path in sorted(web_root.rglob("*.js")):
        for raw in path.read_text(encoding="utf-8").splitlines():
            for m in RE_T_CALL.finditer(raw):
                out.setdefault(m.group(1), path.name)
    return out


def override_strings(web_root: Path) -> set[str]:
    """Claves de VN.OVERRIDES: textos propios de la web, con traducción incluida."""
    path = web_root / "js" / "i18n.js"
    if not path.is_file():
        return set()
    text = path.read_text(encoding="utf-8")
    m = re.search(r"VN\.OVERRIDES\s*=\s*\{(.*?)\n  \};", text, re.S)
    if not m:
        return set()
    return set(re.findall(r'^\s{6}"((?:[^"\\]|\\.)*)":', m.group(1), re.M))


def static_checks(labels: list[Label], defs: dict, *, scenes_with_files: set[str],
                  fg_with_files: set[str], bgm_files: set[str],
                  video_files: set[str], languages: dict,
                  ui_strings: dict[str, str],
                  overrides: set[str] | None = None) -> tuple[list[str], list[str]]:
    """(errores, avisos)."""
    errors: list[str] = []
    warnings: list[str] = []
    names = {lab.name for lab in labels}
    scene_ids = defs["scene_ids"]
    fg_chars = set(defs["fg_chars"])
    aliases = set()
    for lab in labels:
        for st in walk_stmts(lab.body):
            if st["op"] == "show":
                aliases.add(st["tag"])

    used_texts: dict[str, str] = {}

    def note_text(raw, where):
        used_texts.setdefault(raw, where)

    for lab in labels:
        for st in walk_stmts(lab.body):
            where = f"{lab.name}:{st.get('lineno', '?')}"
            op = st["op"]
            if op in ("call", "jump"):
                if st["label"] not in names:
                    errors.append(f"{where}: destino inexistente: {st['label']}")
            if op == "scene" and st["bg"]:
                if st["bg"] not in scene_ids:
                    errors.append(f"{where}: imagen sin definir: bg {st['bg']}")
                elif st["bg"] not in scenes_with_files:
                    errors.append(f"{where}: sin archivo de imagen en ningún conjunto: {st['bg']}")
            if op == "show":
                if st["fg"] not in fg_chars:
                    errors.append(f"{where}: sprite sin definir: {st['fg']}")
                elif st["fg"] not in fg_with_files:
                    errors.append(f"{where}: sprite sin archivo en ningún conjunto: {st['fg']}")
            if op == "hide" and st["tag"] not in aliases and not st["tag"].startswith("fg:"):
                errors.append(f"{where}: hide de un alias no mostrado: {st['tag']}")
            if op == "hide" and st["tag"].startswith("fg:") and st["tag"][3:] not in fg_chars:
                errors.append(f"{where}: hide de sprite sin definir: {st['tag']}")
            if op in ("say", "centered"):
                note_text(st["text"], where)
                if st.get("who") and st["who"][0] == "c":
                    if st["who"][1] not in defs["characters"]:
                        errors.append(f"{where}: personaje sin definir: {st['who'][1]}")
                if st.get("who") and st["who"][0] == "n":
                    note_text(st["who"][1], where)
            if op == "menu":
                for ch in st["choices"]:
                    note_text(ch["text"], where)
            if op == "py" and st["code"].startswith("vn_play_cutscene"):
                pass

    for ch_name, ch in defs["characters"].items():
        note_text(ch["name"], f"personaje {ch_name}")

    for title in list(defs["scene_titles"].values()) + [t[2] for t in defs["bgm_catalog"]]:
        note_text(title, "títulos")

    for key, track in defs["bgm_by_scene"].items():
        if track not in bgm_files:
            errors.append(f"escena {key}: pista sin archivo: {track}")
    for key in scene_ids:
        if key not in defs["bgm_by_scene"]:
            warnings.append(f"escena {key} sin pista BGM asignada")
    for tid, _arc, title in defs["bgm_catalog"]:
        if tid not in bgm_files:
            errors.append(f"sala de música: pista sin archivo: {tid}")

    for vid in ("vid_00_intro", "vid_00_promo_16x9", "vid_a6_overlord",
                "vid_a6b_heroe_victoria", "vid_a6c_heroe_muerte_paz"):
        if vid not in video_files:
            errors.append(f"vídeo sin archivo: {vid}")

    for code, data in languages.items():
        table = data["table"]
        missing_story = [t for t in used_texts if t not in table]
        missing_ui = [t for t in ui_strings if t not in table and t not in (overrides or set())]
        if missing_story:
            warnings.append(
                f"[{code}] {len(missing_story)} cadenas del guion sin traducir "
                f"(se verán en español). Ej.: {missing_story[0][:60]!r}")
        if missing_ui:
            warnings.append(f"[{code}] {len(missing_ui)} cadenas de interfaz sin traducir")
        if data["conflicts"]:
            warnings.append(f"[{code}] {len(data['conflicts'])} traducciones duplicadas en conflicto")

    return errors, warnings


def walk_stmts(stmts):
    for st in stmts:
        yield st
        op = st["op"]
        if op == "if":
            for br in st["branches"]:
                yield from walk_stmts(br["body"])
        elif op == "while":
            yield from walk_stmts(st["body"])
        elif op == "menu":
            for p in st["pre"]:
                yield p
            for ch in st["choices"]:
                yield ch
                yield from walk_stmts(ch["body"])


# --------------------------------------------------------------------------
# Recorrido headless del IR
# --------------------------------------------------------------------------

@dataclass
class RunResult:
    covered: set = field(default_factory=set)
    scenes: set = field(default_factory=set)
    menus: set = field(default_factory=set)
    videos: list = field(default_factory=list)
    final: str = ""
    finished: bool = False
    steps: int = 0
    error: str | None = None


class Simulator:
    """Intérprete del IR con semántica Python (parámetros dinámicos, _return…)."""

    def __init__(self, labels: list[Label], defs: dict, *, max_steps: int = 400_000):
        self.labels = {lab.name: lab for lab in labels}
        self.defaults = defs["defaults"]
        self.reset_values = dict(defs["defaults"])
        self.max_steps = max_steps
        self.scene_ids = set(defs["scene_ids"])
        self.bgm_by_scene = defs["bgm_by_scene"]
        self._code_cache: dict[str, object] = {}

    def compiled(self, expr: str):
        code = self._code_cache.get(expr)
        if code is None:
            code = compile(expr, "<ir>", "eval")
            self._code_cache[expr] = code
        return code

    def run(self, choose, max_steps: int | None = None) -> RunResult:
        res = RunResult()
        store = dict(self.defaults)
        store.setdefault("_return", None)
        store.setdefault("save_name", "")
        frames = [{"label": "start", "stmts": self.labels["start"].body,
                   "i": 0, "scope": {}, "loop": None}]
        limit = max_steps or self.max_steps

        def env():
            d = dict(store)
            for f in frames:
                if f["scope"]:
                    d.update(f["scope"])
            d["_"] = d["___"] = lambda s: s
            d["vn_play_cutscene"] = lambda vid: res.videos.append(vid)
            d["vn_history_reset"] = lambda: None
            d["reset_story_flags"] = lambda: store.update(self.reset_values)
            return d

        def assign(name, value):
            for f in reversed(frames):
                if f["scope"] and name in f["scope"]:
                    f["scope"][name] = value
                    return
            store[name] = value

        def call_label(name, args):
            lab = self.labels.get(name)
            if lab is None:
                raise ValidateError(f"label inexistente: {name}")
            scope = {}
            e = env()
            for idx, (pname, pdefault) in enumerate(lab.params):
                if idx < len(args):
                    scope[pname] = eval(self.compiled(args[idx]), e)  # noqa: S307
                else:
                    scope[pname] = eval(self.compiled(pdefault), e)  # noqa: S307
            frames.append({"label": name, "stmts": lab.body, "i": 0,
                           "scope": scope, "loop": None})
            if name in self.scene_ids:
                res.scenes.add(name)

        def do_return(value):
            while frames and not frames[-1]["label"]:
                frames.pop()
            if frames:
                frames.pop()
            store["_return"] = value

        try:
            while frames and res.steps < limit:
                res.steps += 1
                f = frames[-1]
                if f["i"] >= len(f["stmts"]):
                    if f["loop"] is not None:
                        if eval(self.compiled(f["loop"]), env()):  # noqa: S307
                            f["i"] = 0
                            continue
                        frames.pop()
                        continue
                    if f["label"]:
                        frames.pop()
                        store["_return"] = None
                        continue
                    frames.pop()
                    continue
                st = f["stmts"][f["i"]]
                f["i"] += 1
                op = st["op"]
                if st.get("id"):
                    res.covered.add(st["id"])
                if op in ("say", "centered"):
                    continue
                if op in ("scene", "show", "hide", "pause"):
                    continue
                if op == "py":
                    tree = ast.parse(st["code"], mode="exec")
                    node = tree.body[0]
                    e = env()
                    if isinstance(node, ast.Assign):
                        value = eval(compile(ast.Expression(node.value), "<ir>", "eval"), e)  # noqa: S307
                        for target in node.targets:
                            if isinstance(target, ast.Name):
                                assign(target.id, value)
                            elif isinstance(target, ast.Attribute):
                                assign(target.attr, value)
                    else:
                        eval(compile(ast.Expression(node.value), "<ir>", "eval"), e)  # noqa: S307
                    continue
                if op == "if":
                    for br in st["branches"]:
                        if br["cond"] is None or eval(self.compiled(br["cond"]), env()):  # noqa: S307
                            frames.append({"label": None, "stmts": br["body"], "i": 0,
                                           "scope": {}, "loop": None})
                            break
                    continue
                if op == "while":
                    if eval(self.compiled(st["cond"]), env()):  # noqa: S307
                        frames.append({"label": None, "stmts": st["body"], "i": 0,
                                       "scope": {}, "loop": st["cond"]})
                    continue
                if op == "menu":
                    for p in st["pre"]:
                        if p.get("id"):
                            res.covered.add(p["id"])
                    res.menus.add(st["id"])
                    e = env()
                    eligible = [c for c in st["choices"]
                                if c["cond"] is None or eval(self.compiled(c["cond"]), e)]  # noqa: S307
                    if not eligible:
                        raise ValidateError(f"{st['id']}: menú sin opciones elegibles")
                    choice = choose(eligible)
                    res.covered.add(choice["id"])
                    frames.append({"label": None, "stmts": choice["body"], "i": 0,
                                   "scope": {}, "loop": None})
                    continue
                if op == "call":
                    call_label(st["label"], st["args"])
                    continue
                if op == "jump":
                    while frames and not frames[-1]["label"]:
                        frames.pop()
                    if frames:
                        frames.pop()
                    call_label(st["label"], [])
                    continue
                if op == "return":
                    value = None
                    if st["expr"]:
                        value = eval(self.compiled(st["expr"]), env())  # noqa: S307
                    do_return(value)
                    continue
                if op == "fin":
                    res.final = store.get("vn_final_alcanzado") or ""
                    res.finished = True
                    if store.get("vn_final_video"):
                        res.videos.append(store["vn_final_video"])
                    return res
                raise ValidateError(f"{st.get('id', '?')}: op desconocida en simulación: {op}")
            if res.steps >= limit:
                res.error = f"límite de pasos alcanzado ({limit})"
            elif not res.finished:
                res.error = "la partida terminó sin llegar a la pantalla final"
        except Exception as exc:  # noqa: BLE001
            res.error = f"{type(exc).__name__}: {exc}"
        return res


def playthrough(labels: list[Label], defs: dict, *, max_runs: int = 600,
                patience: int = 80, seed: int = 7, quiet: bool = False):
    """Juega el guion hasta cubrir todas las sentencias (o agotar intentos)."""
    sim = Simulator(labels, defs)
    rng = random.Random(seed)
    all_ids = {st["id"] for lab in labels for st in walk_stmts(lab.body) if st.get("id")}
    covered: set[str] = set()
    scenes: set[str] = set()
    menus: set[str] = set()
    videos: set[str] = set()
    finals: Counter = Counter()
    counts: dict[str, Counter] = {}
    errors: list[str] = []
    runs = 0
    idle = 0
    for runs in range(1, max_runs + 1):
        def choose(eligible):
            # Reparte las opciones: la menos jugada hasta ahora gana.
            best = min(eligible, key=lambda c: (counts.setdefault(c["id"], Counter())[0],
                                                rng.random()))
            counts[best["id"]][0] += 1
            return best

        res = sim.run(choose)
        if res.error:
            errors.append(res.error)
        before = len(covered)
        covered |= res.covered
        scenes |= res.scenes
        menus |= res.menus
        videos |= set(res.videos)
        if res.final:
            finals[res.final] += 1
        if len(covered) == before:
            idle += 1
        else:
            idle = 0
        if not quiet and runs % 50 == 0:
            print(f"    · {runs} partidas: {len(covered)}/{len(all_ids)} sentencias, "
                  f"{len(scenes)} escenas, {len(finals)} finales", flush=True)
        if len(covered) == len(all_ids) and len(finals) >= 9 and idle >= 5:
            break
        if idle >= patience and len(covered) == len(all_ids):
            break
    uncovered = sorted(all_ids - covered)
    return {
        "runs": runs,
        "statements": len(all_ids),
        "covered": len(covered),
        "uncovered": uncovered,
        "scenes": sorted(scenes),
        "scenes_missing": sorted(set(defs["scene_ids"]) - scenes),
        "menus": len(menus),
        "videos": sorted(videos),
        "finals": dict(finals),
        "errors": errors[:10],
    }
