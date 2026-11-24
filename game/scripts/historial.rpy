################################################################################
## historial.rpy — Historial de diálogos persistente entre sesiones.
##
## Ren'Py sólo conserva el diálogo de la partida actual en `_history_list` (y
## sólo si `config.history_length` está definido; ver options.rpy). Aquí se
## registra un callback en `config.history_callbacks` que archiva además cada
## línea en `persistent.vn_history_log`, de modo que el historial sobrevive al
## salir del juego y se puede consultar desde el menú principal.
##
## El log persistente tiene un tope de VN_HISTORY_MAX entradas (se recortan las
## más antiguas) y se deduplica por (rollback_identifier, texto) para que el
## rebobinado y la releerura de líneas no lo llenen de copias.

default persistent.vn_history_log = []

init python:

    ## Tope del historial persistente (las entradas más antiguas se descartan).
    VN_HISTORY_MAX = 1000

    ## Claves (rollback_identifier, texto) ya archivadas en esta ejecución.
    ## Evita duplicados al rebobinar y releer líneas, y por el diálogo actual
    ## que Ren'Py puede registrar dos veces ("current" y al cerrar la línea).
    _vn_history_seen = set()

    def vn_history_reset():
        """Reinicia el seguimiento de duplicados al empezar una partida."""
        _vn_history_seen.clear()

    def vn_history_record(h):
        """Callback de config.history_callbacks: archiva la línea en persistent."""
        what = h.what or ""
        rid = getattr(h, "rollback_identifier", None)

        ## Sólo se deduplica cuando la línea es localizable: dos líneas
        ## distintas sin identificador no deben confundirse entre sí.
        if rid is not None:
            key = (rid, what)
            if key in _vn_history_seen:
                return
            _vn_history_seen.add(key)

        entry = {
            "who": h.who,
            "what": what,
            "who_color": (h.who_args or {}).get("color"),
        }

        log = persistent.vn_history_log
        if log is None:
            log = []
            persistent.vn_history_log = log

        log.append(entry)
        if len(log) > VN_HISTORY_MAX:
            del log[:len(log) - VN_HISTORY_MAX]

    def vn_history_clear():
        """Borra el historial persistente (desde la pantalla de Historial)."""
        log = persistent.vn_history_log
        if log is not None:
            del log[:]

    config.history_callbacks.append(vn_history_record)
