"""smoke_browser.py — Smoke test de la versión web en Chromium (Playwright).

Equivalente web de game/test_smoke.rpy: sirve el sitio bajo una subruta (como en
GitHub Pages) y recorre idioma, menú principal, preferencias, conjuntos de
imágenes, sala de música, galería, partida con decisión, historial, rollback,
guardar/cargar, cambio de idioma y vuelta al inicio. También abre el sitio por
file:// para comprobar que no depende de fetch/CORS.

Uso: python3 tools/build_web.py --smoke   (tras generar el sitio)
Requiere: pip install playwright + playwright install chromium (sólo host).
"""

from __future__ import annotations

import functools
import http.server
import os
import shutil
import socket
import socketserver
import threading
from pathlib import Path


class SmokeError(Exception):
    pass


def chromium_executable() -> str | None:
    """Chromium disponible: VN_CHROMIUM, el caché de Playwright o el del sistema."""
    env = os.environ.get("VN_CHROMIUM")
    if env:
        return env
    cache = Path.home() / ".cache" / "ms-playwright"
    for pattern in ("chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell",
                    "chromium-*/chrome-linux*/chrome", "chromium-*/chrome-linux/chrome"):
        found = sorted(cache.glob(pattern), key=lambda p: p.name, reverse=True)
        for path in found:
            if path.is_file():
                return str(path)
    for name in ("chromium", "chromium-browser", "google-chrome", "chrome"):
        found = shutil.which(name)
        if found:
            return found
    return None


def _free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def _serve(root: Path):
    """Servidor estático en un hilo; devuelve (url_base, función_de_cierre)."""
    port = _free_port()
    socketserver.TCPServer.allow_reuse_address = True

    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args):
            pass

    handler = functools.partial(Quiet, directory=str(root))
    httpd = socketserver.TCPServer(("127.0.0.1", port), handler)
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    return f"http://127.0.0.1:{port}", httpd.shutdown


def run(site: Path, quiet: bool = False) -> bool:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("    AVISO: falta Playwright (pip install playwright); se omite el smoke test.")
        return True

    # Raíz con subruta, como erickfmm.github.io/juegos/visualnovel/cenizaycorona/
    site = Path(site).resolve()
    if not (site / "index.html").is_file():
        print(f"    FALLA no hay sitio generado en {site}")
        return False
    import tempfile
    tmp = Path(tempfile.mkdtemp(prefix="vnweb-smoke-"))
    deep = tmp / "juegos" / "visualnovel"
    deep.mkdir(parents=True, exist_ok=True)
    link = deep / site.name
    if not link.exists():
        link.symlink_to(site, target_is_directory=True)
    base, shutdown = _serve(tmp)
    url = f"{base}/juegos/visualnovel/{site.name}/"
    errors: list[str] = []

    def check(name, fn):
        try:
            fn()
            print(f"    OK  {name}", flush=True)
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{name}: {type(exc).__name__}: {exc}")
            print(f"    FALLA {name}: {type(exc).__name__}: {exc}", flush=True)

    try:
        with sync_playwright() as pw:
            exe = chromium_executable()
            browser = pw.chromium.launch(headless=True, executable_path=exe)
            page = browser.new_page(viewport={"width": 1280, "height": 800})
            console_errors = []
            page.on("pageerror", lambda exc: console_errors.append(str(exc)))

            def goto_main():
                page.goto(url, wait_until="load")
                page.wait_for_selector("#boot-layer", state="detached", timeout=30000)
                if page.locator(".lang-select").count():
                    page.locator(".lang-buttons .btn", has_text="Español").first.click()
                page.wait_for_selector(".mm-nav .nav-btn", timeout=15000)

            def advance_until(selector, limit=200):
                for _ in range(limit):
                    if page.locator(selector).count() and page.locator(selector).first.is_visible():
                        return
                    page.locator("#stage").click(position={"x": 640, "y": 400})
                    page.wait_for_timeout(90)
                raise SmokeError(f"no apareció {selector} tras {limit} avances")

            def open_nav(label):
                page.locator(".nav-btn", has_text=label).first.click()
                page.wait_for_timeout(250)

            check("arranque y selector de idioma", goto_main)

            check("menú principal", lambda: (
                page.wait_for_selector(".mm-title", timeout=5000),
                None if page.locator(".mm-title").inner_text() else (_ for _ in ()).throw(SmokeError("título vacío")),
            ))

            def prefs():
                open_nav("Preferencias")
                page.wait_for_selector("#pref_lang_en", timeout=5000)
                page.locator("#pref_minimax").click()
                assert page.evaluate("VN.persist.imageSet") == "minimax"
                page.locator("#pref_qwen_v3").click()
                assert page.evaluate("VN.persist.imageSet") == "qwen-v3"
                page.locator("#pref_nanobanana").click()
                assert page.evaluate("VN.persist.imageSet") == "nanobanana"
                page.locator("#pref_show_fg").click()
                assert page.evaluate("VN.persist.showFg") is True
                page.locator("#pref_show_fg").click()
                assert page.evaluate("VN.persist.showFg") is False
                page.locator(".gm-return").click()
            check("preferencias y conjuntos de imágenes", prefs)

            def music():
                open_nav("Música")
                page.wait_for_selector(".bgm-track", timeout=5000)
                page.locator(".bgm-track").nth(2).click()
                assert page.evaluate("VN.audio.curId") == page.evaluate("VN_MANIFEST.bgmOrder[2]")
                page.locator(".bgm-now .btn", has_text="Detener").click()
                assert page.evaluate("VN.audio.curId") is None
                page.locator(".gm-return").click()
            check("sala de música", music)

            def gallery_empty():
                open_nav("Galería")
                page.wait_for_selector(".gcard", timeout=5000)
                page.locator(".gm-return").click()
            check("galería antes de jugar", gallery_empty)

            def start():
                page.locator(".mm-nav .nav-btn", has_text="Comenzar").click()
                page.wait_for_timeout(700)
                if page.locator("#video-layer").is_visible():
                    page.locator("#video-layer").click()  # omitir la intro
                advance_until(".choice-btn")
                assert page.evaluate("'a0_e1_1' in (VN.persist.seenScenes)") is True
                page.locator(".choice-btn", has_text="Escribir la lista").click()
                page.wait_for_timeout(400)
                assert page.evaluate("VN.rt.store.vn_nota_celda") == "lista"
            check("partida: intro, primera escena y decisión", start)

            def next_scene():
                for _ in range(120):
                    if page.evaluate("VN.rt.store.vn_current_scene") == "a0_e1_2":
                        return
                    page.locator("#stage").click(position={"x": 640, "y": 400})
                    page.wait_for_timeout(100)
                raise SmokeError("no se llegó a a0_e1_2")
            check("avance a la escena siguiente", next_scene)

            check("escena siguiente desbloqueada en galería", lambda: (
                None if page.evaluate("!!VN.persist.seenScenes['a0_e1_2']") else (_ for _ in ()).throw(SmokeError("a0_e1_2 no registrada")),
            ))

            def history():
                page.locator(".quick-btn", has_text="Historial").click()
                page.wait_for_selector(".hist-row", timeout=5000)
                assert page.locator(".hist-row").count() > 0
                page.locator(".hist-jump").first.click()
                page.wait_for_timeout(400)
            check("historial y «Ir a esta línea»", history)

            def save_load():
                page.locator(".quick-btn", has_text="Guardar").first.click()
                page.wait_for_selector(".slot", timeout=5000)
                page.locator(".slot").first.click()
                page.wait_for_timeout(500)
                if page.locator("#confirm-yes").count():
                    page.locator("#confirm-yes").click()
                page.wait_for_timeout(400)
                assert page.evaluate("!!VN.db.get('save:1:1', null)") is True
                page.locator(".gm-return").click()
                page.locator(".quick-btn", has_text="G.Guardar").click()
                page.wait_for_timeout(300)
                page.locator(".quick-btn", has_text="G.Cargar").click()
                page.wait_for_timeout(600)
            check("guardar, quick save y cargar", save_load)

            check("rollback con «Atrás»", lambda: page.locator(".quick-btn", has_text="Atrás").click())

            def languages():
                page.locator(".quick-btn", has_text="Preferencias").click()
                page.wait_for_selector("#pref_lang_en", timeout=5000)
                page.locator("#pref_lang_en").click()
                page.wait_for_timeout(600)
                assert page.locator(".gm-title").inner_text() == "Preferences"
                page.locator("#pref_lang_ja").click()
                page.wait_for_timeout(600)
                assert page.locator(".gm-title").inner_text() != "Preferences"
                page.locator("#pref_lang_es").click()
                page.wait_for_timeout(600)
                assert page.locator(".gm-title").inner_text() == "Preferencias"
                page.locator(".gm-return").click()
            check("cambio de idioma EN/JA/ES", languages)

            def gallery_unlocked():
                # Como en test_smoke.rpy: ShowMenu("gallery") desde la partida.
                page.evaluate("VN.ui.openMenu('gallery')")
                page.wait_for_selector(".gcard", timeout=5000)
                page.locator(".gcard:not([disabled])").first.click()
                page.wait_for_selector(".gview img", timeout=5000)
                page.locator(".gview-hud .btn", has_text="Cerrar").click()
                page.locator(".gm-return").click()
            check("galería desbloqueada y visor", gallery_unlocked)

            def to_main():
                page.locator(".quick-btn", has_text="Volver al inicio").click()
                page.locator("#confirm-yes").click()
                page.wait_for_selector(".mm-title", timeout=5000)
            check("volver al inicio con confirmación", to_main)

            check("historial persistente desde el menú", lambda: (
                open_nav("Historial"),
                page.wait_for_selector(".hist-row", timeout=5000),
            ))

            check("sin errores JS en la consola", lambda: (
                None if not console_errors else (_ for _ in ()).throw(SmokeError("; ".join(console_errors[:3]))),
            ))

            # file:// — sin servidor, para comprobar que no depende de fetch.
            def file_mode():
                page2 = browser.new_page()
                page2.goto(site.resolve().joinpath("index.html").as_uri(), wait_until="load")
                page2.wait_for_selector(".lang-select, .mm-title", timeout=15000)
                page2.close()
            check("funciona también por file://", file_mode)

            browser.close()
    finally:
        shutdown()
        import shutil
        shutil.rmtree(tmp, ignore_errors=True)

    if errors:
        print(f"    {len(errors)} comprobaciones fallaron")
        return False
    print("    Smoke test del navegador: todo en verde")
    return True
