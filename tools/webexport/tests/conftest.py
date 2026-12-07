import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tools"))

from webexport import defs as D  # noqa: E402
from webexport import rpy_parse as P  # noqa: E402


@pytest.fixture(scope="session")
def project():
    if not (ROOT / "game" / "script.rpy").is_file():
        pytest.skip("no está el proyecto Ren'Py")
    return ROOT


@pytest.fixture(scope="session")
def labels(project):
    files = [project / "game" / "script.rpy"] + sorted((project / "game" / "scripts").glob("arco_*/*.rpy"))
    out = []
    for f in files:
        out.extend(P.parse_labels(f.read_text(encoding="utf-8"), str(f.relative_to(project))))
    P.assign_ids(out)
    return out


@pytest.fixture(scope="session")
def game_defs(project):
    return D.collect(project)
