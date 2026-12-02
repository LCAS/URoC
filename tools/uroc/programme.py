"""Programme mapping reports: framework evidence matrix and Core coverage.

This is the accreditation payoff of the BoK. A university maps its modules
to BoK items once; the crosswalks then turn that into the module by outcome
matrix an accreditation panel asks for, plus a coverage check against the
community-recognition rule in mappings/coverage-rules.yaml.
"""

from __future__ import annotations

from collections import defaultdict

from .model import Repo


def analyse(repo: Repo, prog: dict) -> dict:
    covers: dict[str, dict[str, str]] = defaultdict(dict)  # item -> module -> level
    for mod in prog.get("modules") or []:
        for item_id, level in (mod.get("covers") or {}).items():
            covers[item_id][mod["code"]] = level

    core = [i for i in repo.sorted_items() if i.get("tier") == "core" and i.get("status") != "deprecated"]
    assessed = [i["id"] for i in core if "assessed" in covers.get(i["id"], {}).values()]
    taught_only = [i["id"] for i in core if i["id"] in covers and i["id"] not in assessed]
    missing = [i["id"] for i in core if i["id"] not in covers]
    share = len(assessed) / len(core) if core else 0.0

    rules = (repo.coverage_rules or {}).get("community_recognition", {})
    min_share = rules.get("min_core_assessed_share", 0.0)
    must = rules.get("required_knowledge_areas", [])
    per_ka = {}
    for ka in repo.kas:
        ids = [i["id"] for i in core if i["ka"] == ka["code"]]
        if ids:
            per_ka[ka["code"]] = (sum(1 for i in ids if i in assessed), len(ids))
    ka_failures = [k for k in must if k in per_ka and per_ka[k][0] == 0]
    passed = share >= min_share and not ka_failures

    return {
        "covers": covers, "core": core, "assessed": assessed, "taught_only": taught_only,
        "missing": missing, "share": share, "min_share": min_share, "per_ka": per_ka,
        "ka_failures": ka_failures, "passed": passed, "required_kas": must,
    }


def framework_matrix(repo: Repo, prog: dict, fw_id: str) -> tuple[list[str], list[tuple[str, dict]]]:
    fw = repo.frameworks[fw_id]
    codes = [o["code"] for o in fw.get("outcomes") or []]
    rows = []
    for mod in prog.get("modules") or []:
        cells = {}
        for item_id, level in (mod.get("covers") or {}).items():
            for r in repo.crosswalks.get(fw_id, []):
                if r["bok_id"] != item_id:
                    continue
                mark = _mark(level, r["strength"])
                prev = cells.get(r["outcome"])
                if prev is None or _rank(mark) > _rank(prev):
                    cells[r["outcome"]] = mark
        rows.append((mod["code"], cells))
    return codes, rows


def _mark(level: str, strength: str) -> str:
    if level == "assessed":
        return "A" if strength == "primary" else "a"
    return "T" if strength == "primary" else "t"


def _rank(mark: str) -> int:
    return {"t": 1, "T": 2, "a": 3, "A": 4}[mark]


def _link(text: str, url: str | None) -> str:
    return f"[{text}]({url})" if url else text


def markdown_report(repo: Repo, prog: dict) -> str:
    res = analyse(repo, prog)
    lines = [
        f"# Programme mapping report: {prog.get('programme')}",
        "",
        f"**Institution:** {_link(repo.institution_name(prog), (repo.institution(prog) or {}).get('url'))}  ",
        *([f"**Programme page:** <{prog['url']}>  "] if prog.get("url") else []),
        f"**Mapped against BoK version:** {prog.get('bok_version')} (repository version {repo.version})  ",
        f"**File:** `{repo.rel(prog['_path'])}`",
    ]
    if prog.get("fictional"):
        lines += ["", "> This is a fictional example used to demonstrate the tooling."]
    verdict = "meets" if res["passed"] else "does not yet meet"
    lines += [
        "",
        "## Core coverage",
        "",
        f"{len(res['assessed'])} of {len(res['core'])} Core items are assessed "
        f"(**{res['share']:.0%}**; the community-recognition rule asks for at least {res['min_share']:.0%}"
        + (f" and at least one assessed Core item in each of {', '.join(res['required_kas'])}" if res["required_kas"] else "")
        + f"). This mapping **{verdict}** the rule.",
        "",
        "| Knowledge Area | Core items assessed |",
        "|---|---|",
    ]
    for ka, (a, n) in res["per_ka"].items():
        flag = " (required, none assessed)" if ka in res["ka_failures"] else ""
        lines.append(f"| {ka} | {a} of {n}{flag} |")
    lines += [
        "",
        f"- Taught but not assessed: {', '.join(res['taught_only']) or 'none'}",
        f"- Not covered: {', '.join(res['missing']) or 'none'}",
    ]
    for fw_id in prog.get("accreditation_frameworks") or []:
        if fw_id not in repo.frameworks:
            continue
        fw = repo.frameworks[fw_id]
        codes, rows = framework_matrix(repo, prog, fw_id)
        if not codes:
            continue
        lines += [
            "",
            f"## Evidence matrix: {fw.get('name')}",
            "",
            "Derived from the module mapping and `mappings/crosswalks/"
            f"bok-{fw_id}.csv`. **A** assessed (primary mapping), **a** assessed (supporting), "
            "**T** taught (primary), **t** taught (supporting).",
            "",
            "| Module | " + " | ".join(codes) + " |",
            "|---|" + "---|" * len(codes),
        ]
        for code, cells in rows:
            lines.append(f"| {code} | " + " | ".join(cells.get(c, "") for c in codes) + " |")
        hit = {c for _, cells in rows for c in cells}
        assessed_hit = {c for _, cells in rows for c, m in cells.items() if m in "Aa"}
        gaps = [c for c in codes if c not in hit]
        weak = [c for c in codes if c in hit and c not in assessed_hit]
        lines += [
            "",
            f"- Outcomes with no evidence from BoK items: {', '.join(gaps) or 'none'}",
            f"- Outcomes taught but not assessed: {', '.join(weak) or 'none'}",
            "",
            "Outcomes with no BoK evidence are not necessarily missing from the programme: they may be met by "
            "content outside the BoK (for example general engineering science). Check them in the programme's own matrix.",
        ]
    if repo.profiles:
        from .profiles import fit
        lines += ["", "## Fit to job profiles", "",
                  "How well the programme covers each job profile in `profiles/`. Taught counts as *aware*, assessed as *apply*.", "",
                  "| Profile | Fit | Missing |", "|---|---|---|"]
        for prof in sorted(repo.profiles, key=lambda p: p["id"]):
            f = fit(repo, prog, prof)
            label = prof.get("title") + (" (fictional)" if prof.get("fictional") else "")
            lines.append(f"| {label} | {f['score']:.0%} | {', '.join(i for i, _ in f['missing']) or '-'} |")
    return "\n".join(lines) + "\n"
