"""Verificación de extremo a extremo del guion real (sin navegador).

Es la misma comprobación que hace build_web.py antes de generar el sitio:
sintaxis cubierta, destinos válidos, assets presentes y un recorrido headless
que debe llegar a las 222 escenas, las 46 decisiones y los 9 finales.
"""

from webexport import validate as V


def test_static_checks(labels, game_defs, project):
    sets = ["nanobanana", "minimax", "qwen-v1", "qwen-v2", "qwen-v3"]
    scenes = set()
    for key, asset in game_defs["scene_ids"].items():
        for s in sets:
            if (project / "game" / "images" / "renders" / s / asset / f"{asset}.jpg").is_file():
                scenes.add(key)
                break
    fg = set()
    for char in game_defs["fg_chars"]:
        for s in sets:
            d = project / "game" / "images" / "renders" / s / "fg" / char
            if (d / f"{char}.png").is_file() or (d / "anim.json").is_file():
                fg.add(char)
                break
    bgm = {p.stem for p in (project / "game" / "audio" / "bgm").glob("*.opus")}
    videos = {p.stem for p in (project / "game" / "videos").glob("*.webm")}
    ui = V.runtime_strings(project / "tools" / "web")
    overrides = V.override_strings(project / "tools" / "web")
    errors, warnings = V.static_checks(
        labels, game_defs, scenes_with_files=scenes, fg_with_files=fg,
        bgm_files=bgm, video_files=videos, languages={}, ui_strings=ui,
        overrides=overrides)
    assert errors == []


def test_playthrough_covers_story(labels, game_defs):
    rep = V.playthrough(labels, game_defs, max_runs=600, patience=80, quiet=True)
    assert rep["errors"] == []
    assert rep["scenes_missing"] == []
    assert rep["menus"] == 46
    assert len(rep["finals"]) == 9
    assert len(rep["videos"]) == 4
    # Ninguna sentencia de una escena puede quedar sin ejecutar; las que quedan
    # son ramas defensivas de los enrutadores (igual de inalcanzables en Ren'Py).
    dead_scenes = [u for u in rep["uncovered"]
                   if "_e" in u.split(":", 1)[0] and not u.startswith("arco")]
    assert dead_scenes == []
