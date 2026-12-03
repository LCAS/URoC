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


# Outcome statuses in a programme, best first
OUTCOME_STATUS = {
    "met": "Assessed with primary evidence in a compulsory module",
    "supporting": "Assessed in compulsory modules, but only through supporting mappings",
    "optional": "Assessed only in optional modules",
    "taught": "Taught but not assessed",
    "none": "No evidence from BoK items",
}


def is_compulsory(mod: dict) -> bool:
    return mod.get("compulsory", True) is not False


def outcome_status(prog: dict, codes: list[str], rows: list[tuple[str, dict]]) -> dict[str, str]:
    """Classify each outcome by the best evidence a graduate is guaranteed to have, whatever options they take."""
    compulsory = {m["code"]: is_compulsory(m) for m in prog.get("modules") or []}
    status = {}
    for code in codes:
        marks = [(cells[code], compulsory.get(mod, True)) for mod, cells in rows if code in cells]
        if any(m == "A" and c for m, c in marks):
            status[code] = "met"
        elif any(m == "a" and c for m, c in marks):
            status[code] = "supporting"
        elif any(m in "Aa" for m, _ in marks):
            status[code] = "optional"
        elif marks:
            status[code] = "taught"
        else:
            status[code] = "none"
    return status


def report_frameworks(repo: Repo, prog: dict) -> list[str]:
    """Every framework with outcomes: those the programme declares first, then the rest for reference."""
    declared = [f for f in prog.get("accreditation_frameworks") or [] if f in repo.frameworks]
    others = sorted(f for f in repo.frameworks if f not in declared)
    return [f for f in declared + others if repo.frameworks[f].get("outcomes")]


def framework_coverage(repo: Repo, prog: dict, fw_id: str) -> tuple[int, int]:
    """(outcomes met, total outcomes) for one framework: met = assessed with primary evidence in a compulsory module."""
    codes, rows = framework_matrix(repo, prog, fw_id)
    status = outcome_status(prog, codes, rows)
    return sum(1 for s in status.values() if s == "met"), len(codes)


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
    declared = set(prog.get("accreditation_frameworks") or [])
    for fw_id in report_frameworks(repo, prog):
        fw = repo.frameworks[fw_id]
        codes, rows = framework_matrix(repo, prog, fw_id)
        role = ("Declared in `accreditation_frameworks`." if fw_id in declared else
                "For reference: not declared in `accreditation_frameworks`.")
        lines += [
            "",
            f"## Evidence matrix: {fw.get('name')}",
            "",
            role + (" The framework's outcome list is not yet verified against the official source."
                    if not fw.get("verified") else ""),
            "",
            "Derived from the module mapping and `mappings/crosswalks/"
            f"bok-{fw_id}.csv`. **A** assessed (primary mapping), **a** assessed (supporting), "
            "**T** taught (primary), **t** taught (supporting). Optional modules are marked *(optional)*.",
            "",
            "| Module | " + " | ".join(codes) + " |",
            "|---|" + "---|" * len(codes),
        ]
        optional = {m["code"] for m in prog.get("modules") or [] if not is_compulsory(m)}
        for code, cells in rows:
            label = f"{code} *(optional)*" if code in optional else code
            lines.append(f"| {label} | " + " | ".join(cells.get(c, "") for c in codes) + " |")
        status = outcome_status(prog, codes, rows)
        met = sum(1 for s in status.values() if s == "met")
        lines += [
            "",
            f"**{met} of {len(codes)}** outcomes are assessed with primary evidence in compulsory modules, "
            "so every graduate meets them whatever options they take.",
            "",
        ]
        for key, label in OUTCOME_STATUS.items():
            if key == "met":
                continue
            lines.append(f"- {label}: {', '.join(c for c in codes if status[c] == key) or 'none'}")
        lines += [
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
