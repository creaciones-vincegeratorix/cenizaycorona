################################################################################
## videos.rpy — Reproducción de videos (intro, promo inactivo 15s y finales).
##
## Los videos fuente viven en guion/videos/*.mp4 y build.sh los transcodifica a
## game/videos/*.webm (VP9 + Opus 720p) en cada compilación.
##   - vid_00_promo_16x9        : tras 15 s sin interacción en el menú principal
##   - vid_00_intro             : al comenzar una nueva partida (inicio)
##   - vid_a6_overlord          : final canónico Arco 6 (Overlord)
##   - vid_a6b_heroe_victoria   : final canónico Arco 6b (Victoria del Héroe)
##   - vid_a6c_heroe_muerte_paz : final canónico Arco 6c (Muerte y Paz)

init -9 python:
    import os
    import time

    ## En desarrollo local sin prepare_assets, añade guion/ al searchpath para
    ## poder localizar guion/videos/*.mp4 como respaldo.
    _local_guion_root = os.path.join(config.basedir, 'guion')
    if os.path.isdir(_local_guion_root) and _local_guion_root not in config.searchpath:
        config.searchpath.append(_local_guion_root)

    VN_PROMO_IDLE_SECONDS = 15.0
    _vn_menu_last_activity = time.monotonic()
    _vn_promo_started = False
    _vn_promo_shown_at = 0.0

    def vn_video_path(video_id):
        """Devuelve la ruta cargable de un video (.webm preferido, .mp4 respaldo)."""
        for ext in ("webm", "mp4"):
            cand = "videos/{}.{}".format(video_id, ext)
            if renpy.loadable(cand):
                return cand
        return None

    def vn_play_cutscene(video_id):
        """Reproduce una cinemática a pantalla completa (omisible por clic/tecla)."""
        path = vn_video_path(video_id)
        if not path:
            return False
        renpy.music.stop(channel="music", fadeout=0.4)
        return renpy.movie_cutscene(path, stop_music=True)

    def vn_menu_reset_idle():
        """Reinicia el temporizador de inactividad del menú principal."""
        store._vn_menu_last_activity = time.monotonic()

    def vn_menu_check_idle():
        """Lanza el video promocional si el jugador lleva 15 s inactivo en el menú."""
        if not getattr(store, "main_menu", False):
            return
        if not renpy.get_screen("main_menu"):
            return
        if renpy.get_screen("vn_promo_video") or renpy.get_screen("confirm"):
            return
        ## No interrumpir si hay otra pantalla de menú abierta.
        for scr in ("preferences", "load", "save", "history", "about", "help",
                    "gallery", "vn_gallery_viewer", "music_room"):
            if renpy.get_screen(scr):
                vn_menu_reset_idle()
                return
        if time.monotonic() - store._vn_menu_last_activity >= VN_PROMO_IDLE_SECONDS:
            path = vn_video_path("vid_00_promo_16x9")
            if path:
                store._vn_promo_started = False
                store._vn_promo_shown_at = time.monotonic()
                renpy.show_screen("vn_promo_video", video_path=path)
                renpy.restart_interaction()
            else:
                vn_menu_reset_idle()

    def vn_promo_tick():
        """Cierra la pantalla promocional en cuanto finaliza el video."""
        playing = renpy.music.is_playing(channel="movie")
        if playing:
            store._vn_promo_started = True
            return
        elapsed = time.monotonic() - store._vn_promo_shown_at
        if store._vn_promo_started or elapsed >= 2.5:
            renpy.hide_screen("vn_promo_video")
            renpy.restart_interaction()

    class VnIdleTracker(renpy.Displayable):
        """Displayable invisible 0x0 que detecta cualquier interacción en el menú
        principal para reiniciar el contador de 15 segundos sin consumir eventos."""

        def __init__(self, **kwargs):
            super(VnIdleTracker, self).__init__(**kwargs)

        def render(self, width, height, st, at):
            return renpy.Render(0, 0)

        def event(self, ev, x, y, st):
            try:
                import pygame_sdl2 as pg
                active_types = (
                    pg.MOUSEMOTION,
                    pg.MOUSEBUTTONDOWN,
                    pg.MOUSEBUTTONUP,
                    pg.KEYDOWN,
                    pg.KEYUP,
                    pg.FINGERDOWN,
                    pg.FINGERMOTION,
                    pg.FINGERUP,
                )
                if ev.type in active_types:
                    vn_menu_reset_idle()
            except Exception:
                pass
            return None


screen vn_promo_video(video_path):

    modal True
    zorder 200

    on "show" action Stop("music", fadeout=0.4)
    on "hide" action [Stop("movie"), Function(vn_menu_reset_idle), Function(vn_bgm_play_menu)]

    add Solid("#000000")

    add Movie(play=video_path, loop=False, size=(1280, 720), channel="movie"):
        align (0.5, 0.5)

    timer 0.4 repeat True action Function(vn_promo_tick)

    ## Cualquier clic, toque o tecla cierra la promo y vuelve al menú principal.
    button:
        xfill True
        yfill True
        background None
        action [Stop("movie"), Hide("vn_promo_video")]

    text _("Pulsa o haz clic para volver al menú"):
        style "pref_note"
        xalign 0.98
        yalign 0.97

    key "K_ESCAPE" action [Stop("movie"), Hide("vn_promo_video")]
    key "K_SPACE" action [Stop("movie"), Hide("vn_promo_video")]
    key "K_RETURN" action [Stop("movie"), Hide("vn_promo_video")]
