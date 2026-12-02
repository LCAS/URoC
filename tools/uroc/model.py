"""Load the URoC repository content into memory.

Everything the other modules need is read here, once, so that validation,
generation and reporting all see exactly the same data.
"""

from __future__ import annotations

import csv
import re
from dataclasses import dataclass, field
from pathlib import Path

import yaml

ID_RE = re.compile(r"^(?P<ka>[A-Z]{2,4})-(?P<major>\d+)\.(?P<minor>\d+)$")
ID_IN_TEXT_RE = re.compile(r"\b[A-Z]{2,4}-\d+\.\d+\b")

PROFICIENCY = ["aware", "apply", "lead"]
STATUS_ORDER = ["draft", "review", "stable", "deprecated"]
COVERAGE_LEVELS = ["taught", "assessed"]


@dataclass
class LoadError:
    path: Path
    message: str


@dataclass
class Repo:
    root: Path
    version: str = "0.0.0"
    kas: list[dict] = field(default_factory=list)
    items: dict[str, dict] = field(default_factory=dict)
    concepts: dict[str, dict] = field(default_factory=dict)
    frameworks: dict[str, dict] = field(default_factory=dict)
    crosswalks: dict[str, list[dict]] = field(default_factory=dict)
    institutions: dict[str, dict] = field(default_factory=dict)
    programmes: list[dict] = field(default_factory=list)
    labs: list[dict] = field(default_factory=list)
    profiles: list[dict] = field(default_factory=list)
    coverage_rules: dict = field(default_factory=dict)
    load_errors: list[LoadError] = field(default_factory=list)
    # raw documents keyed by path, for schema validation
    documents: dict[Path, tuple[str, object]] = field(default_factory=dict)

    # ----- convenience -------------------------------------------------
    @property
    def ka_codes(self) -> list[str]:
        return [ka["code"] for ka in self.kas]

    def ka(self, code: str) -> dict | None:
        return next((k for k in self.kas if k["code"] == code), None)

    def items_in(self, ka_code: str) -> list[dict]:
        return sorted(
            (i for i in self.items.values() if i.get("ka") == ka_code),
            key=lambda i: id_sort_key(i["id"], self.ka_codes),
        )

    def sorted_items(self) -> list[dict]:
        return sorted(self.items.values(), key=lambda i: id_sort_key(i["id"], self.ka_codes))

    def mappings_for(self, item_id: str) -> dict[str, list[dict]]:
        """framework id -> crosswalk rows for one item."""
        out: dict[str, list[dict]] = {}
        for fw, rows in self.crosswalks.items():
            hits = [r for r in rows if r.get("bok_id") == item_id]
            if hits:
                out[fw] = hits
        return out

    def institution(self, prog: dict) -> dict | None:
        """The registry entry for a programme's institution, if it exists."""
        return self.institutions.get(prog.get("institution"))

    def institution_name(self, prog: dict) -> str:
        inst = self.institution(prog)
        return inst["name"] if inst else str(prog.get("institution") or "")

    def programme_label(self, prog: dict) -> str:
        """'Programme, Institution': programme titles alone are not unique."""
        name = self.institution_name(prog)
        return f"{prog.get('programme')}, {name}" if name else str(prog.get("programme"))

    def rel(self, path: Path) -> str:
        try:
            return str(path.relative_to(self.root))
        except ValueError:
            return str(path)


def id_sort_key(item_id: str, ka_order: list[str]) -> tuple:
    m = ID_RE.match(item_id or "")
    if not m:
        return (999, 0, 0, item_id or "")
    ka = m["ka"]
    idx = ka_order.index(ka) if ka in ka_order else 998
    return (idx, int(m["major"]), int(m["minor"]), item_id)


def _load_yaml(repo: Repo, path: Path, kind: str):
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        repo.load_errors.append(LoadError(path, f"YAML parse error: {exc}"))
        return None
    repo.documents[path] = (kind, data)
    return data


def load_repo(root: Path | str = ".") -> Repo:
    root = Path(root).resolve()
    repo = Repo(root=root)

    version_file = root / "VERSION"
    if version_file.exists():
        repo.version = version_file.read_text(encoding="utf-8").strip()

    # Knowledge Areas
    ka_file = root / "bok" / "knowledge-areas.yaml"
    if ka_file.exists():
        data = _load_yaml(repo, ka_file, "knowledge-areas") or {}
        repo.kas = list(data.get("knowledge_areas", []) or [])
    else:
        repo.load_errors.append(LoadError(ka_file, "missing Knowledge Area registry"))

    # Concepts
    concept_file = root / "bok" / "concepts.yaml"
    if concept_file.exists():
        data = _load_yaml(repo, concept_file, "concepts") or {}
        for c in data.get("concepts", []) or []:
            if isinstance(c, dict) and "id" in c:
                repo.concepts[c["id"]] = c
    else:
        repo.load_errors.append(LoadError(concept_file, "missing concept registry"))

    # Items
    for path in sorted((root / "bok").glob("*/items/*.yaml")):
        data = _load_yaml(repo, path, "item")
        if not isinstance(data, dict):
            continue
        data["_path"] = path
        data["_folder_ka"] = path.parent.parent.name
        item_id = data.get("id")
        if item_id in repo.items:
            other = repo.rel(repo.items[item_id]["_path"])
            repo.load_errors.append(LoadError(path, f"duplicate item id {item_id} (also in {other})"))
            continue
        if item_id:
            repo.items[item_id] = data

    # Frameworks
    for path in sorted((root / "mappings" / "frameworks").glob("*.yaml")):
        data = _load_yaml(repo, path, "framework")
        if isinstance(data, dict) and "id" in data:
            data["_path"] = path
            repo.frameworks[data["id"]] = data

    # Crosswalks: mappings/crosswalks/bok-<framework>.csv
    for path in sorted((root / "mappings" / "crosswalks").glob("bok-*.csv")):
        fw = path.stem[len("bok-"):]
        rows = []
        with path.open(newline="", encoding="utf-8") as fh:
            reader = csv.DictReader(fh)
            for lineno, row in enumerate(reader, start=2):
                row = {k.strip(): (v or "").strip() for k, v in row.items() if k}
                row["_path"] = path
                row["_line"] = lineno
                rows.append(row)
        repo.crosswalks[fw] = rows

    # Institutions
    inst_file = root / "mappings" / "institutions.yaml"
    if inst_file.exists():
        data = _load_yaml(repo, inst_file, "institutions") or {}
        for inst in data.get("institutions", []) or []:
            if not isinstance(inst, dict) or "id" not in inst:
                continue
            if inst["id"] in repo.institutions:
                repo.load_errors.append(LoadError(inst_file, f"duplicate institution id {inst['id']}"))
                continue
            repo.institutions[inst["id"]] = inst

    # Programmes
    for path in sorted((root / "mappings" / "programmes").glob("*.yaml")):
        if path.name.startswith("_"):
            continue
        data = _load_yaml(repo, path, "programme")
        if isinstance(data, dict):
            data["_path"] = path
            repo.programmes.append(data)

    rules = root / "mappings" / "coverage-rules.yaml"
    if rules.exists():
        repo.coverage_rules = _load_yaml(repo, rules, "coverage-rules") or {}

    # Labs
    labs_file = root / "labs" / "registry.yaml"
    if labs_file.exists():
        data = _load_yaml(repo, labs_file, "labs") or {}
        repo.labs = list(data.get("labs", []) or [])

    # Job profiles
    for path in sorted((root / "profiles").glob("*.yaml")):
        if path.name.startswith("_"):
            continue
        data = _load_yaml(repo, path, "profile")
        if isinstance(data, dict):
            data["_path"] = path
            repo.profiles.append(data)

    return repo
