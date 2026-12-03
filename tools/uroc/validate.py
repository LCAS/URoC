"""Consistency checks for the whole repository.

Each check returns Findings. Errors fail CI; warnings are reported and only
fail CI with --strict. Keep messages actionable: say what is wrong and how
to fix it.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path

from jsonschema import Draft202012Validator

from .model import COVERAGE_LEVELS, ID_IN_TEXT_RE, ID_RE, Repo

SCHEMA_FOR_KIND = {
    "item": "item.schema.json",
    "knowledge-areas": "knowledge-areas.schema.json",
    "concepts": "concepts.schema.json",
    "framework": "framework.schema.json",
    "programme": "programme.schema.json",
    "institutions": "institutions.schema.json",
    "labs": "labs.schema.json",
    "coverage-rules": "coverage-rules.schema.json",
    "profile": "profile.schema.json",
}

# Every one of these directories must contain a README.md
README_DIRS = [
    "scope", "scope/workshops", "scope/position-papers", "scope/surveys",
    "bok", "mappings", "mappings/frameworks", "mappings/crosswalks",
    "mappings/programmes", "labs", "patterns", "profiles", "tooling", "tooling/vscode-uroc", "schema", "tools", "docs",
    ".claude", ".github/workflows",
]
KA_README_HEADINGS = ["## Scope", "## Maintainers"]

# Files whose references to paths, make targets and uroc commands must stay true
AGENT_DOC_GLOBS = [
    "AGENTS.md", "CLAUDE.md", "README.md", "CONTRIBUTING.md", "GOVERNANCE.md",
    ".github/copilot-instructions.md", ".github/instructions/*.md",
    ".claude/commands/*.md", "docs/*.md", "*/README.md", "bok/*/README.md",
    "mappings/*/README.md", "profiles/README.md", "tooling/README.md", "tooling/*/README.md",
]


@dataclass
class Finding:
    level: str  # "error" | "warning"
    path: str
    message: str
    line: int | None = None

    def format(self, style: str = "text") -> str:
        if style == "github":
            loc = f"file={self.path}" + (f",line={self.line}" if self.line else "")
            return f"::{self.level} {loc}::{self.message}"
        loc = self.path + (f":{self.line}" if self.line else "")
        return f"{self.level.upper():7} {loc}: {self.message}"


def _err(path, msg, line=None):
    return Finding("error", str(path), msg, line)


def _warn(path, msg, line=None):
    return Finding("warning", str(path), msg, line)


# --------------------------------------------------------------------------
def check_load(repo: Repo) -> list[Finding]:
    return [_err(repo.rel(e.path), e.message) for e in repo.load_errors]


def check_schemas(repo: Repo) -> list[Finding]:
    out = []
    schema_dir = repo.root / "schema"
    validators = {}
    for kind, fname in SCHEMA_FOR_KIND.items():
        p = schema_dir / fname
        if not p.exists():
            out.append(_err(repo.rel(p), f"missing schema for {kind}"))
            continue
        validators[kind] = Draft202012Validator(json.loads(p.read_text(encoding="utf-8")))
    for path, (kind, data) in repo.documents.items():
        v = validators.get(kind)
        if v is None:
            continue
        clean = _strip_private(data)
        for e in sorted(v.iter_errors(clean), key=lambda e: list(e.absolute_path)):
            where = "/".join(str(p) for p in e.absolute_path) or "(root)"
            out.append(_err(repo.rel(path), f"schema: {where}: {e.message}"))
    return out


def _strip_private(data):
    if isinstance(data, dict):
        return {k: _strip_private(v) for k, v in data.items() if not str(k).startswith("_")}
    if isinstance(data, list):
        return [_strip_private(v) for v in data]
    return data


def check_knowledge_areas(repo: Repo) -> list[Finding]:
    out = []
    bok = repo.root / "bok"
    codes = repo.ka_codes
    if len(codes) != len(set(codes)):
        out.append(_err("bok/knowledge-areas.yaml", "duplicate Knowledge Area codes"))
    folders = {p.name for p in bok.iterdir() if p.is_dir()} if bok.exists() else set()
    for code in codes:
        if code not in folders:
            out.append(_err(f"bok/{code}", f"Knowledge Area {code} is registered but has no folder; create bok/{code}/ with README.md and items/"))
            continue
        readme = bok / code / "README.md"
        if not readme.exists():
            out.append(_err(repo.rel(readme), "every Knowledge Area needs a README.md"))
        else:
            text = readme.read_text(encoding="utf-8")
            for h in KA_README_HEADINGS:
                if h not in text:
                    out.append(_err(repo.rel(readme), f"missing required heading '{h}'"))
            for block in ("ka-items", "ka-graph"):
                if f"<!-- BEGIN GENERATED:{block} -->" not in text:
                    out.append(_err(repo.rel(readme), f"missing generated block markers for '{block}'"))
        if not (bok / code / "items").is_dir():
            out.append(_err(f"bok/{code}", "missing items/ folder"))
    for f in sorted(folders - set(codes)):
        out.append(_err(f"bok/{f}", f"folder bok/{f} is not a registered Knowledge Area in bok/knowledge-areas.yaml"))
    return out


def check_items(repo: Repo) -> list[Finding]:
    out = []
    for item_id, item in repo.items.items():
        path = repo.rel(item["_path"])
        m = ID_RE.match(item_id)
        if not m:
            continue  # schema reports it
        if item["_path"].stem != item_id:
            out.append(_err(path, f"file name must match the id: rename to {item_id}.yaml"))
        if m["ka"] != item.get("ka"):
            out.append(_err(path, f"id prefix {m['ka']} does not match ka '{item.get('ka')}'"))
        if item.get("ka") != item["_folder_ka"]:
            out.append(_err(path, f"item with ka '{item.get('ka')}' is stored under bok/{item['_folder_ka']}/"))
        if item.get("ka") not in repo.ka_codes:
            out.append(_err(path, f"unknown Knowledge Area '{item.get('ka')}'"))

        for field in ("requires", "related", "replaced_by"):
            for ref in item.get(field, []) or []:
                if ref == item_id:
                    out.append(_err(path, f"{field} refers to the item itself"))
                elif ref not in repo.items:
                    out.append(_err(path, f"{field}: unknown item {ref}"))
                elif field == "requires" and repo.items[ref].get("status") == "deprecated" and item.get("status") != "deprecated":
                    out.append(_warn(path, f"requires deprecated item {ref}; point to its replacement"))

        status = item.get("status")
        if status == "deprecated" and not item.get("replaced_by") and not item.get("deprecation_note"):
            out.append(_err(path, "deprecated items need replaced_by or deprecation_note"))
        if status != "deprecated" and item.get("replaced_by"):
            out.append(_err(path, "replaced_by is only allowed on deprecated items"))

        for c in item.get("concepts", []) or []:
            if c not in repo.concepts:
                out.append(_err(path, f"unknown concept '{c}'; add it to bok/concepts.yaml or use an existing one"))

        ka = repo.ka(item.get("ka"))
        if ka and ka.get("tier") == "extended" and item.get("tier") == "core":
            out.append(_warn(path, f"core item in an Extended Knowledge Area ({ka['code']}); check the tier"))

        if not repo.mappings_for(item_id) and status in ("review", "stable"):
            out.append(_warn(path, "item has no crosswalk mapping to any framework"))

    out += _check_cycles(repo)

    used = {c for i in repo.items.values() for c in (i.get("concepts") or [])}
    for c in sorted(set(repo.concepts) - used):
        out.append(_warn("bok/concepts.yaml", f"concept '{c}' is not used by any item"))
    for c in repo.concepts.values():
        for rel in c.get("broader", []) or []:
            if rel not in repo.concepts:
                out.append(_err("bok/concepts.yaml", f"concept '{c['id']}': broader concept '{rel}' is unknown"))
    return out


def _check_cycles(repo: Repo) -> list[Finding]:
    graph = {i: [r for r in (it.get("requires") or []) if r in repo.items] for i, it in repo.items.items()}
    WHITE, GREY, BLACK = 0, 1, 2
    colour = dict.fromkeys(graph, WHITE)
    out, stack = [], []

    def visit(n):
        colour[n] = GREY
        stack.append(n)
        for m in graph[n]:
            if colour[m] == GREY:
                cyc = stack[stack.index(m):] + [m]
                out.append(_err(repo.rel(repo.items[n]["_path"]), "prerequisite cycle: " + " -> ".join(cyc)))
            elif colour[m] == WHITE:
                visit(m)
        stack.pop()
        colour[n] = BLACK

    for n in sorted(graph):
        if colour[n] == WHITE:
            visit(n)
    return out


def check_crosswalks(repo: Repo) -> list[Finding]:
    out = []
    for fw, rows in repo.crosswalks.items():
        if fw not in repo.frameworks:
            path = repo.rel(rows[0]["_path"]) if rows else f"mappings/crosswalks/bok-{fw}.csv"
            out.append(_err(path, f"no framework '{fw}' in mappings/frameworks/{fw}.yaml"))
            continue
        codes = {o["code"] for o in repo.frameworks[fw].get("outcomes", []) or []}
        seen = set()
        for r in rows:
            path, line = repo.rel(r["_path"]), r["_line"]
            for col in ("bok_id", "outcome", "strength"):
                if not r.get(col):
                    out.append(_err(path, f"missing value in column '{col}'", line))
            bid, code = r.get("bok_id"), r.get("outcome")
            if bid and bid not in repo.items:
                out.append(_err(path, f"unknown item {bid}", line))
            elif bid and repo.items[bid].get("status") == "deprecated":
                out.append(_warn(path, f"mapping for deprecated item {bid}", line))
            if code and code not in codes:
                out.append(_err(path, f"unknown {fw} outcome '{code}'", line))
            if r.get("strength") and r["strength"] not in ("primary", "supporting"):
                out.append(_err(path, "strength must be 'primary' or 'supporting'", line))
            if (bid, code) in seen:
                out.append(_err(path, f"duplicate mapping {bid} -> {code}", line))
            seen.add((bid, code))
    return out


def check_framework_coverage(repo: Repo) -> list[Finding]:
    """Every outcome of a framework listed in coverage-rules.yaml needs Core evidence of the required strength."""
    out = []
    path = "mappings/coverage-rules.yaml"
    rank = {"supporting": 1, "primary": 2}
    for fw, rule in ((repo.coverage_rules or {}).get("framework_coverage") or {}).items():
        if fw not in repo.frameworks:
            out.append(_err(path, f"framework_coverage names unknown framework '{fw}'; "
                                  f"add mappings/frameworks/{fw}.yaml or remove the rule"))
            continue
        need = rule.get("every_outcome", "primary")
        best: dict[str, int] = {}
        for r in repo.crosswalks.get(fw, []):
            item = repo.items.get(r.get("bok_id"))
            if not item or item.get("tier") != "core" or item.get("status") == "deprecated":
                continue
            best[r["outcome"]] = max(best.get(r["outcome"], 0), rank.get(r.get("strength"), 0))
        short = [o["code"] for o in repo.frameworks[fw].get("outcomes") or [] if best.get(o["code"], 0) < rank[need]]
        if short:
            out.append(_warn(f"mappings/crosswalks/bok-{fw}.csv",
                             f"{len(short)} {fw} outcome(s) have no {need} mapping from a Core item: {', '.join(short)}; "
                             f"add or extend Core items and crosswalk rows (rule in {path})"))
    return out


def check_programmes(repo: Repo) -> list[Finding]:
    out = []
    for prog in repo.programmes:
        path = repo.rel(prog["_path"])
        codes = set()
        for mod in prog.get("modules", []) or []:
            if mod.get("code") in codes:
                out.append(_err(path, f"duplicate module code {mod.get('code')}"))
            codes.add(mod.get("code"))
            for item_id, level in (mod.get("covers") or {}).items():
                if item_id not in repo.items:
                    out.append(_err(path, f"module {mod.get('code')}: unknown item {item_id}"))
                elif repo.items[item_id].get("status") == "deprecated":
                    out.append(_warn(path, f"module {mod.get('code')}: {item_id} is deprecated"))
                if level not in COVERAGE_LEVELS:
                    out.append(_err(path, f"module {mod.get('code')}: {item_id} must be 'taught' or 'assessed'"))
        inst_id = prog.get("institution")
        inst = repo.institutions.get(inst_id)
        if inst is None:
            out.append(_err(path, f"unknown institution '{inst_id}': add it to mappings/institutions.yaml "
                                  "or use an existing institution id"))
        else:
            if bool(inst.get("fictional")) != bool(prog.get("fictional")):
                out.append(_err(path, f"programme fictional={bool(prog.get('fictional'))} but institution "
                                      f"'{inst_id}' fictional={bool(inst.get('fictional'))}: fictional programmes "
                                      "belong to fictional institutions and real ones to real institutions"))
            if not prog["_path"].stem.startswith(f"{inst_id}-"):
                out.append(_warn(path, f"file name should start with the institution id: {inst_id}-<programme>.yaml"))
        fws = prog.get("accreditation_frameworks", []) or []
        for fw in fws:
            if fw not in repo.frameworks:
                out.append(_err(path, f"unknown framework '{fw}'"))
    return out


def check_institutions(repo: Repo) -> list[Finding]:
    used = {p.get("institution") for p in repo.programmes}
    path = "mappings/institutions.yaml"
    return [_warn(path, f"institution '{i}' has no programme mapping; remove it or add a mapping")
            for i in repo.institutions if i not in used]


def check_labs(repo: Repo) -> list[Finding]:
    out = []
    ids = set()
    for lab in repo.labs:
        if lab.get("id") in ids:
            out.append(_err("labs/registry.yaml", f"duplicate lab id {lab.get('id')}"))
        ids.add(lab.get("id"))
        for item_id in lab.get("covers", []) or []:
            if item_id not in repo.items:
                out.append(_err("labs/registry.yaml", f"lab {lab.get('id')}: unknown item {item_id}"))
        if lab.get("status") in ("piloted", "published") and not lab.get("repo"):
            out.append(_err("labs/registry.yaml", f"lab {lab.get('id')}: status {lab.get('status')} needs a repo URL"))
    return out


def check_profiles(repo: Repo) -> list[Finding]:
    out = []
    ids = set()
    for prof in repo.profiles:
        path = repo.rel(prof["_path"])
        pid = prof.get("id")
        if pid in ids:
            out.append(_err(path, f"duplicate profile id {pid}"))
        ids.add(pid)
        if pid and prof["_path"].stem != pid:
            out.append(_err(path, f"file name must match the id: rename to {pid}.yaml"))
        for item_id in (prof.get("needs") or {}):
            if item_id not in repo.items:
                out.append(_err(path, f"needs unknown item {item_id}"))
            elif repo.items[item_id].get("status") == "deprecated":
                out.append(_warn(path, f"needs deprecated item {item_id}; point to its replacement"))
        if prof.get("status") == "validated":
            ev = prof.get("evidence") or {}
            if prof.get("fictional"):
                out.append(_err(path, "a fictional profile cannot be validated"))
            if (ev.get("employers_consulted") or 0) < 2:
                out.append(_err(path, "validated profiles need at least two employers consulted (docs/job-profiles.md)"))
        for std in (prof.get("evidence") or {}).get("standards") or []:
            if std not in repo.frameworks:
                out.append(_warn(path, f"standard '{std}' is not a framework in mappings/frameworks/"))
    return out


def check_readmes(repo: Repo) -> list[Finding]:
    out = []
    for d in README_DIRS:
        p = repo.root / d
        if p.is_dir() and not (p / "README.md").exists():
            out.append(_err(d, "every area needs a README.md explaining what goes here"))
        elif not p.is_dir():
            out.append(_err(d, "expected directory is missing"))
    return out


_PATH_TOKEN = re.compile(r"`([^`\s]+)`")
_MAKE_RE = re.compile(r"`make ([a-z][a-z0-9-]*)")
_UROC_RE = re.compile(r"`(?:python -m )?uroc ([a-z][a-z-]*)")
_ROOT_FILES = {"VERSION", "Makefile", "CHANGELOG.md", "CITATION.cff", "LICENSE", "LICENSE-CODE",
               "AGENTS.md", "CLAUDE.md", "README.md", "CONTRIBUTING.md", "GOVERNANCE.md",
               "CODE_OF_CONDUCT.md", "mkdocs.yml", "pyproject.toml", "package.json"}


def check_docs_references(repo: Repo, uroc_commands: list[str]) -> list[Finding]:
    """Keep agent instructions and docs honest: referenced paths, make targets
    and uroc commands must exist."""
    out = []
    makefile = repo.root / "Makefile"
    targets = set()
    if makefile.exists():
        targets = set(re.findall(r"^([a-z][a-z0-9-]*):", makefile.read_text(encoding="utf-8"), re.M))
    files = set()
    for g in AGENT_DOC_GLOBS:
        files.update(repo.root.glob(g))
    for f in sorted(files):
        if not f.is_file():
            continue
        rel = repo.rel(f)
        in_fence = False
        for lineno, line in enumerate(f.read_text(encoding="utf-8").splitlines(), start=1):
            if line.strip().startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            for tok in _PATH_TOKEN.findall(line):
                if not _looks_like_path(tok):
                    continue
                target = (repo.root / tok.rstrip("/")).resolve()
                if not target.exists():
                    out.append(_err(rel, f"refers to `{tok}`, which does not exist", lineno))
            for t in _MAKE_RE.findall(line):
                if targets and t not in targets:
                    out.append(_err(rel, f"refers to `make {t}`, but the Makefile has no such target", lineno))
            for c in _UROC_RE.findall(line):
                if c not in uroc_commands:
                    out.append(_err(rel, f"refers to `uroc {c}`, which is not a uroc command", lineno))
    return out


def _looks_like_path(tok: str) -> bool:
    if any(ch in tok for ch in "<>*{}$|=:@") or tok.startswith(("http", "-", ".github/workflows/*")):
        return False
    if ID_IN_TEXT_RE.fullmatch(tok.replace(".yaml", "")) and "/" not in tok:
        return False
    if tok in _ROOT_FILES:
        return True
    if "/" in tok:
        first = tok.split("/")[0]
        return first in {"bok", "mappings", "labs", "patterns", "profiles", "tooling", "scope", "schema", "tools",
                         "docs", ".github", ".claude", "build"} and not tok.startswith("build/")
    return False


# --------------------------------------------------------------------------
def run_all(repo: Repo, uroc_commands: list[str]) -> list[Finding]:
    findings: list[Finding] = []
    findings += check_load(repo)
    findings += check_schemas(repo)
    findings += check_knowledge_areas(repo)
    findings += check_items(repo)
    findings += check_crosswalks(repo)
    findings += check_framework_coverage(repo)
    findings += check_institutions(repo)
    findings += check_programmes(repo)
    findings += check_labs(repo)
    findings += check_profiles(repo)
    findings += check_readmes(repo)
    findings += check_docs_references(repo, uroc_commands)
    return findings
