"""Generate derived content: indexes, Mermaid diagrams and synced agent rules.

Generated text lives either in whole files that start with GENERATED_HEADER,
or between markers inside hand-written files:

    <!-- BEGIN GENERATED:name -->
    ...
    <!-- END GENERATED:name -->

Never edit inside the markers by hand; run `make generate` instead.
"""

from __future__ import annotations

import json
import re
from collections import Counter, defaultdict
from pathlib import Path

from .model import Repo

GENERATED_HEADER = "<!-- GENERATED FILE: do not edit by hand. Run `make generate` to update. -->"
SHARED_RE = re.compile(r"<!-- BEGIN SHARED:(?P<name>[a-z-]+) -->\n(?P<body>.*?)<!-- END SHARED:(?P=name) -->", re.S)
GROUP_LABEL = {"industry-gap": "Industry-gap", "classical": "Classical core", "cross-cutting": "Cross-cutting"}
STATUS_ICON = {"draft": "draft", "review": "in review", "stable": "stable", "deprecated": "deprecated"}


class MarkerError(Exception):
    pass


def replace_block(text: str, name: str, body: str) -> str:
    begin, end = f"<!-- BEGIN GENERATED:{name} -->", f"<!-- END GENERATED:{name} -->"
    if begin not in text or end not in text:
        raise MarkerError(f"missing markers for generated block '{name}'")
    pre, rest = text.split(begin, 1)
    _, post = rest.split(end, 1)
    return f"{pre}{begin}\n{body.rstrip()}\n{end}{post}"


def node(item_id: str) -> str:
    return item_id.replace("-", "_").replace(".", "_")


def esc(text: str) -> str:
    return (text or "").replace('"', "'").replace("[", "(").replace("]", ")")


# --------------------------------------------------------------------------
# Mermaid builders
def ka_overview_graph(repo: Repo) -> str:
    edges = Counter()
    for item in repo.items.values():
        for req in item.get("requires") or []:
            if req in repo.items:
                a, b = repo.items[req]["ka"], item["ka"]
                if a != b:
                    edges[(a, b)] += 1
    lines = ["```mermaid", "flowchart LR"]
    by_group = defaultdict(list)
    for ka in repo.kas:
        by_group[ka.get("group", "classical")].append(ka)
    for group, kas in by_group.items():
        lines.append(f'  subgraph {group.replace("-", "_")}["{GROUP_LABEL.get(group, group)}"]')
        for ka in kas:
            n = len(repo.items_in(ka["code"]))
            lines.append(f'    {ka["code"]}["{ka["code"]}<br/>{esc(ka["name"])}<br/>({n} items)"]')
        lines.append("  end")
    for (a, b), n in sorted(edges.items()):
        lines.append(f"  {a} -->|{n}| {b}")
    lines += [
        "  classDef gap fill:#E8EFF7,stroke:#002D5F,color:#002D5F;",
        "  classDef core fill:#ffffff,stroke:#0096FF,color:#002D5F;",
    ]
    gap = [k["code"] for k in repo.kas if k.get("group") == "industry-gap"]
    other = [k["code"] for k in repo.kas if k.get("group") != "industry-gap"]
    if gap:
        lines.append(f"  class {','.join(gap)} gap;")
    if other:
        lines.append(f"  class {','.join(other)} core;")
    lines.append("```")
    return "\n".join(lines)


def ka_item_graph(repo: Repo, ka_code: str) -> str:
    items = repo.items_in(ka_code)
    if not items:
        return "_No items yet._"
    lines = ["```mermaid", "flowchart TD"]
    external = set()
    for it in items:
        cls = "deprecated" if it.get("status") == "deprecated" else it.get("tier", "core")
        lines.append(f'  {node(it["id"])}["{it["id"]}<br/>{esc(it["title"])}"]:::{cls}')
    for it in items:
        for req in it.get("requires") or []:
            if req in repo.items and repo.items[req]["ka"] != ka_code:
                external.add(req)
            lines.append(f"  {node(req)} --> {node(it['id'])}")
        for rep in it.get("replaced_by") or []:
            lines.append(f"  {node(it['id'])} -.->|replaced by| {node(rep)}")
    for ext in sorted(external):
        t = repo.items[ext]["title"]
        lines.append(f'  {node(ext)}(["{ext}<br/>{esc(t)}"]):::external')
    lines += [
        "  classDef core fill:#E8EFF7,stroke:#002D5F,color:#002D5F;",
        "  classDef extended fill:#ffffff,stroke:#0096FF,stroke-dasharray: 4 2,color:#002D5F;",
        "  classDef external fill:#f4f4f4,stroke:#999999,color:#555555;",
        "  classDef deprecated fill:#f4f4f4,stroke:#bbbbbb,color:#999999;",
        "```",
        "",
        "Arrows point from a prerequisite to the item that builds on it. Rounded grey nodes are prerequisites from other Knowledge Areas; dashed boxes are Extended tier.",
    ]
    return "\n".join(lines)


def concept_item_graph(repo: Repo) -> str:
    lines = ["```mermaid", "flowchart LR"]
    for ka in repo.kas:
        items = [i for i in repo.items_in(ka["code"]) if i.get("concepts")]
        if not items:
            continue
        lines.append(f'  subgraph ka_{ka["code"]}["{ka["code"]}"]')
        for it in items:
            lines.append(f'    {node(it["id"])}["{it["id"]}"]')
        lines.append("  end")
    used = sorted({c for i in repo.items.values() for c in (i.get("concepts") or [])})
    for c in used:
        name = repo.concepts.get(c, {}).get("name", c)
        lines.append(f'  c_{c.replace("-", "_")}(("{esc(name)}")):::concept')
    for it in repo.sorted_items():
        for c in it.get("concepts") or []:
            lines.append(f'  c_{c.replace("-", "_")} --- {node(it["id"])}')
    lines += ["  classDef concept fill:#002D5F,stroke:#002D5F,color:#ffffff;", "```"]
    return "\n".join(lines)


def concept_cooccurrence_graph(repo: Repo) -> str:
    pairs = Counter()
    for it in repo.items.values():
        cs = sorted(set(it.get("concepts") or []))
        for i, a in enumerate(cs):
            for b in cs[i + 1:]:
                pairs[(a, b)] += 1
    lines = ["```mermaid", "flowchart LR"]
    used = sorted({c for p in pairs for c in p})
    for c in used:
        lines.append(f'  c_{c.replace("-", "_")}(("{esc(repo.concepts.get(c, {}).get("name", c))}"))')
    for (a, b), n in sorted(pairs.items()):
        lines.append(f'  c_{a.replace("-", "_")} ---|{n}| c_{b.replace("-", "_")}')
    for c in repo.concepts.values():
        for br in c.get("broader") or []:
            if c["id"] in used and br in used:
                lines.append(f'  c_{c["id"].replace("-", "_")} -.->|narrower than| c_{br.replace("-", "_")}')
    lines.append("```")
    return "\n".join(lines)


# --------------------------------------------------------------------------
# Tables
def ka_table(repo: Repo) -> str:
    rows = ["| Code | Knowledge Area | Group | Tier | Items | Maintainers |", "|---|---|---|---|---|---|"]
    for ka in repo.kas:
        items = repo.items_in(ka["code"])
        maint = ", ".join(ka.get("maintainers") or []) or "_vacant_"
        rows.append(f'| [{ka["code"]}]({ka["code"]}/README.md) | {ka["name"]} | {GROUP_LABEL.get(ka.get("group"), ka.get("group"))} '
                    f'| {ka.get("tier", "")} | {len(items)} | {maint} |')
    return "\n".join(rows)


def stats_block(repo: Repo) -> str:
    status = Counter(i.get("status") for i in repo.items.values())
    tiers = Counter(i.get("tier") for i in repo.items.values())
    parts = [
        f"- Version: **{repo.version}**",
        f"- Knowledge Areas: **{len(repo.kas)}**, items: **{len(repo.items)}** "
        f"(core {tiers.get('core', 0)}, extended {tiers.get('extended', 0)})",
        "- Status: " + ", ".join(f"{s} {status.get(s, 0)}" for s in ("draft", "review", "stable", "deprecated")),
        f"- Concepts: **{len(repo.concepts)}**, frameworks: **{len(repo.frameworks)}**, "
        f"crosswalk rows: **{sum(len(r) for r in repo.crosswalks.values())}**",
        f"- Programme mappings: **{len(repo.programmes)}**, job profiles: **{len(repo.profiles)}**, labs registered: **{len(repo.labs)}**",
    ]
    return "\n".join(parts)


def ka_items_table(repo: Repo, ka_code: str) -> str:
    items = repo.items_in(ka_code)
    if not items:
        return "_No items yet. Propose one with the \"New item\" issue form or a pull request._"
    rows = ["| ID | Title | Tier | Status | Requires | Concepts | Frameworks |", "|---|---|---|---|---|---|---|"]
    for it in items:
        req = ", ".join(it.get("requires") or []) or "-"
        con = ", ".join(it.get("concepts") or []) or "-"
        fws = ", ".join(sorted(repo.mappings_for(it["id"]))) or "-"
        rows.append(f'| [{it["id"]}](items/{it["id"]}.yaml) | {it["title"]} | {it.get("tier")} | '
                    f'{STATUS_ICON.get(it.get("status"), it.get("status"))} | {req} | {con} | {fws} |')
    return "\n".join(rows)


def _item_links(ids: list[str] | None) -> str:
    """Item ids linked to their YAML files, relative to mappings/crosswalks/README.md."""
    if not ids:
        return "-"
    return ", ".join(f"[{i}](../../bok/{i.split('-')[0]}/items/{i}.yaml)" for i in sorted(ids, key=_id_key))


def _id_key(item_id: str):
    ka, num = item_id.split("-", 1)
    return (ka, *(int(n) for n in num.split(".")))


def framework_coverage(repo: Repo) -> str:
    out = []
    for fw_id, fw in sorted(repo.frameworks.items()):
        rows = repo.crosswalks.get(fw_id, [])
        outcomes = fw.get("outcomes") or []
        out.append(f"### {fw.get('name', fw_id)} (`{fw_id}`)\n")
        if not outcomes:
            out.append(f"_Outcome list not yet populated ({fw.get('note', 'see framework file')})._\n")
            continue
        prim: dict[str, list[str]] = {}
        supp: dict[str, list[str]] = {}
        for r in rows:
            target = prim if r.get("strength") == "primary" else supp if r.get("strength") == "supporting" else None
            if target is not None and r.get("bok_id"):
                target.setdefault(r["outcome"], []).append(r["bok_id"])
        out.append("| Outcome | Title | Primary | Supporting |")
        out.append("|---|---|---|---|")
        for o in outcomes:
            c = o["code"]
            out.append(f"| {c} | {o.get('title', '')} | {_item_links(prim.get(c))} | {_item_links(supp.get(c))} |")
        missing = [o["code"] for o in outcomes if not prim.get(o["code"]) and not supp.get(o["code"])]
        out.append("")
        out.append(f"Outcomes with no mapped BoK item: {', '.join(missing) if missing else 'none'}.\n")
    return "\n".join(out)


def programme_list(repo: Repo) -> str:
    if not repo.programmes:
        return "_No programme mappings yet._"
    from .programme import framework_coverage as coverage

    fws = [f for f, fw in sorted(repo.frameworks.items()) if fw.get("outcomes")]
    head = [repo.frameworks[f].get("short_name", f) for f in fws]
    rows = ["| File | Programme | Institution | BoK version | Modules | Fictional example | " + " | ".join(head) + " |",
            "|---|---|---|---|---|---|" + "---|" * len(fws)]
    for p in sorted(repo.programmes, key=lambda p: p["_path"].name):
        cells = []
        for f in fws:
            met, total = coverage(repo, p, f)
            cell = f"{met} of {total}"
            cells.append(f"**{cell}**" if f in (p.get("accreditation_frameworks") or []) else cell)
        inst = repo.institution(p) or {}
        name = f'[{p.get("programme")}]({p["url"]})' if p.get("url") else p.get("programme")
        where = f'[{inst["name"]}]({inst["url"]})' if inst.get("url") else repo.institution_name(p)
        rows.append(f'| [{p["_path"].name}]({p["_path"].name}) | {name} | {where} | '
                    f'{p.get("bok_version")} | {len(p.get("modules") or [])} | {"yes" if p.get("fictional") else "no"} | '
                    + " | ".join(cells) + " |")
    rows += ["", "Framework columns: outcomes assessed with primary evidence in compulsory modules, out of all outcomes. "
                 "**Bold**: a framework the programme declares in `accreditation_frameworks`. "
                 "Each programme's report has the full evidence matrix for every framework."]
    return "\n".join(rows)


def lab_table(repo: Repo) -> str:
    if not repo.labs:
        return "_No labs registered yet._"
    rows = ["| Lab | Status | Covers | Platform | Repository |", "|---|---|---|---|---|"]
    for lab in repo.labs:
        repo_link = f"[link]({lab['repo']})" if lab.get("repo") else "-"
        rows.append(f'| {lab["title"]} (`{lab["id"]}`) | {lab.get("status")} | {", ".join(lab.get("covers") or [])} | '
                    f'{lab.get("platform", "-")} | {repo_link} |')
    return "\n".join(rows)


def lab_gaps(repo: Repo) -> str:
    covered = {i for lab in repo.labs for i in (lab.get("covers") or [])}
    gap_kas = [k["code"] for k in repo.kas if k.get("group") == "industry-gap"]
    lines = []
    for code in gap_kas:
        items = [i["id"] for i in repo.items_in(code) if i.get("status") != "deprecated"]
        missing = [i for i in items if i not in covered]
        lines.append(f"- **{code}**: {len(items) - len(missing)} of {len(items)} items have a lab"
                     + (f"; still needed for {', '.join(missing)}" if missing else ""))
    return "\n".join(lines)


def profile_table(repo: Repo) -> str:
    if not repo.profiles:
        return "_No job profiles yet._"
    rows = ["| Profile | Level | Status | Items needed | Evidence | Fictional example |", "|---|---|---|---|---|---|"]
    for p in sorted(repo.profiles, key=lambda p: p["id"]):
        ev = p.get("evidence") or {}
        evidence = f"{ev.get('employers_consulted', 0)} employers, {ev.get('recruiters_consulted', 0)} recruiters"
        rows.append(f"| [{p['title']}]({p['_path'].name}) | {p.get('level')} | {p.get('status')} | "
                    f"{len(p.get('needs') or {})} | {evidence} | {'yes' if p.get('fictional') else 'no'} |")
    return "\n".join(rows)


def item_demand(repo: Repo) -> str:
    from .profiles import demand
    if not repo.profiles:
        return "_No job profiles yet._"
    rows = [f"Share of the {len(repo.profiles)} profiles that need each item. Hints flag tier questions for maintainers; "
            "they are not decisions, and they only mean something once profiles are employer-validated.", "",
            "| Item | Title | Tier | Profiles needing it | At apply or lead | Hint |", "|---|---|---|---|---|---|"]
    for r in demand(repo):
        rows.append(f"| {r['id']} | {r['title']} | {r['tier']} | {r['count']} ({r['share']:.0%}) | {r['apply_or_lead']} | {r['hint']} |")
    return "\n".join(rows)


def programme_fit(repo: Repo) -> str:
    from .profiles import fit
    if not repo.profiles or not repo.programmes:
        return "_Needs at least one profile and one programme mapping._"
    profs = sorted(repo.profiles, key=lambda p: p["id"])
    rows = ["| Programme | " + " | ".join(p["title"] for p in profs) + " |", "|---|" + "---|" * len(profs)]
    for prog in repo.programmes:
        rows.append(f"| {repo.programme_label(prog)} | " + " | ".join(f"{fit(repo, prog, p)['score']:.0%}" for p in profs) + " |")
    return "\n".join(rows)


# --------------------------------------------------------------------------
# Agent documentation
def repo_map(repo: Repo) -> str:
    rows = ["| Path | Purpose |", "|---|---|"]
    dirs = sorted([p for p in repo.root.iterdir() if p.is_dir() and not p.name.startswith(".") and p.name not in
                   {"build", "node_modules", "site", "venv", ".venv"} and not p.name.endswith(".egg-info")])
    dirs += [repo.root / ".github", repo.root / ".claude"]
    for d in dirs:
        readme = d / "README.md"
        if d.name == ".github":
            readme = d / "workflows" / "README.md"
        elif d.name == ".claude":
            readme = d / "README.md"
        rows.append(f"| `{d.name}/` | {_first_sentence(readme)} |")
    return "\n".join(rows)


def _first_sentence(readme: Path) -> str:
    if not readme.exists():
        return "(no README)"
    for line in readme.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if s and not s.startswith(("#", "<!--", ">", "|", "-", "```")):
            m = re.match(r"(.+?[.!?])(\s|$)", s)
            return (m.group(1) if m else s).replace("|", "\\|")
    return "(no description)"


def item_fields(repo: Repo) -> str:
    schema = json.loads((repo.root / "schema" / "item.schema.json").read_text(encoding="utf-8"))
    req = set(schema.get("required", []))
    rows = ["| Field | Required | Meaning |", "|---|---|---|"]
    for name, spec in schema.get("properties", {}).items():
        rows.append(f"| `{name}` | {'yes' if name in req else 'no'} | {spec.get('description', '')} |")
    return "\n".join(rows)


def make_commands(repo: Repo) -> str:
    text = (repo.root / "Makefile").read_text(encoding="utf-8")
    rows = ["| Command | What it does |", "|---|---|"]
    for target, help_ in re.findall(r"^([a-z][a-z0-9-]*):.*?## (.+)$", text, re.M):
        rows.append(f"| `make {target}` | {help_} |")
    return "\n".join(rows)


def shared_blocks(repo: Repo) -> dict[str, str]:
    agents = (repo.root / "AGENTS.md").read_text(encoding="utf-8")
    return {m["name"]: m["body"].rstrip() for m in SHARED_RE.finditer(agents)}


# --------------------------------------------------------------------------
def concepts_page(repo: Repo) -> str:
    rows = ["| Concept | Definition | Broader | Used by |", "|---|---|---|---|"]
    users = defaultdict(list)
    for it in repo.sorted_items():
        for c in it.get("concepts") or []:
            users[c].append(it["id"])
    for c in sorted(repo.concepts.values(), key=lambda c: c["id"]):
        rows.append(f'| `{c["id"]}` {c.get("name", "")} | {c.get("definition", "")} | '
                    f'{", ".join(c.get("broader") or []) or "-"} | {", ".join(users.get(c["id"], [])) or "_unused_"} |')
    return "\n".join([
        GENERATED_HEADER, "",
        "# Concept map",
        "",
        "Concepts are the tool-independent ideas that items are written around. They link items across Knowledge Areas, "
        "and they are what stays stable when tools change. Edit the registry in `bok/concepts.yaml`.",
        "",
        "## Concepts and the items that use them",
        "",
        concept_item_graph(repo),
        "",
        "## Which concepts appear together",
        "",
        "Edge labels count the items that use both concepts.",
        "",
        concept_cooccurrence_graph(repo),
        "",
        "## Concept registry",
        "",
        "\n".join(rows),
        "",
    ])


def planned_outputs(repo: Repo) -> dict[Path, str]:
    """Return {path: expected full content} for every generated file."""
    out: dict[Path, str] = {}

    def block(path: Path, name: str, body: str):
        current = out.get(path) or path.read_text(encoding="utf-8")
        out[path] = replace_block(current, name, body)

    root = repo.root
    bok_readme = root / "bok" / "README.md"
    block(bok_readme, "ka-table", ka_table(repo))
    block(bok_readme, "ka-graph", ka_overview_graph(repo))
    block(bok_readme, "stats", stats_block(repo))
    for ka in repo.kas:
        readme = root / "bok" / ka["code"] / "README.md"
        if readme.exists():
            block(readme, "ka-items", ka_items_table(repo, ka["code"]))
            block(readme, "ka-graph", ka_item_graph(repo, ka["code"]))
    out[root / "bok" / "concepts.md"] = concepts_page(repo)
    block(root / "mappings" / "crosswalks" / "README.md", "framework-coverage", framework_coverage(repo))
    block(root / "mappings" / "programmes" / "README.md", "programme-list", programme_list(repo))
    block(root / "labs" / "README.md", "lab-table", lab_table(repo))
    block(root / "labs" / "README.md", "lab-gaps", lab_gaps(repo))
    block(root / "README.md", "stats", stats_block(repo))
    prof_readme = root / "profiles" / "README.md"
    if prof_readme.exists():
        block(prof_readme, "profile-table", profile_table(repo))
        block(prof_readme, "programme-fit", programme_fit(repo))
        block(prof_readme, "item-demand", item_demand(repo))

    agents = root / "AGENTS.md"
    block(agents, "repo-map", repo_map(repo))
    block(agents, "item-fields", item_fields(repo))
    block(agents, "commands", make_commands(repo))
    shared = shared_blocks(repo)
    for target in (root / "CLAUDE.md", root / ".github" / "copilot-instructions.md"):
        for name, body in shared.items():
            current = out.get(target) or target.read_text(encoding="utf-8")
            if f"<!-- BEGIN GENERATED:{name} -->" in current:
                block(target, name, body)
    return out


def generate(repo: Repo, check: bool = False) -> list[str]:
    """Write generated content. With check=True, write nothing and return the
    list of files that are out of date."""
    stale = []
    for path, content in planned_outputs(repo).items():
        current = path.read_text(encoding="utf-8") if path.exists() else None
        if current != content:
            stale.append(repo.rel(path))
            if not check:
                path.write_text(content, encoding="utf-8")
    return stale
