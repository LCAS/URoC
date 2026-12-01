import shutil
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
COPY = ["bok", "mappings", "labs", "profiles", "schema", "scope", "patterns", "docs", "tools", ".claude", ".github",
        "AGENTS.md", "CLAUDE.md", "README.md", "CONTRIBUTING.md", "GOVERNANCE.md", "Makefile", "VERSION",
        "CHANGELOG.md", "CITATION.cff", "LICENSE", "LICENSE-CODE", "CODE_OF_CONDUCT.md", "mkdocs.yml",
        "pyproject.toml", "package.json"]


@pytest.fixture()
def repo_copy(tmp_path):
    """A disposable copy of the repository content to break on purpose."""
    for name in COPY:
        src = ROOT / name
        if src.is_dir():
            shutil.copytree(src, tmp_path / name, ignore=shutil.ignore_patterns("__pycache__"))
        elif src.exists():
            shutil.copy(src, tmp_path / name)
    return tmp_path
