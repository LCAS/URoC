"""Job profiles: how well programmes prepare for roles, and which items roles need.

A profile lists BoK items with the depth a role needs: aware, apply or lead.
A programme mapping gives each item as taught (counts as aware) or assessed
(counts as apply). "lead" is developed at work, so a programme meets a lead
need when it assesses the item; the report says so.
"""

from __future__ import annotations

from .model import PROFICIENCY, Repo

PROGRAMME_LEVEL = {"taught": "aware", "assessed": "apply"}


def rank(level: str | None) -> int:
    return PROFICIENCY.index(level) + 1 if level in PROFICIENCY else 0


def programme_levels(prog: dict) -> dict[str, str]:
    """item -> best proficiency the programme evidences."""
    best: dict[str, str] = {}
    for mod in prog.get("modules") or []:
        for item_id, cov in (mod.get("covers") or {}).items():
            lvl = PROGRAMME_LEVEL.get(cov)
            if lvl and rank(lvl) > rank(best.get(item_id)):
                best[item_id] = lvl
    return best


def fit(repo: Repo, prog: dict, profile: dict) -> dict:
    have = programme_levels(prog)
    met, partial, missing = [], [], []
    for item_id, need in (profile.get("needs") or {}).items():
        target = min(rank(need), rank("apply"))  # programmes can at most evidence "apply"
        got = rank(have.get(item_id))
        if got >= target:
            met.append(item_id)
        elif got > 0:
            partial.append((item_id, need, have[item_id]))
        else:
            missing.append((item_id, need))
    total = len(profile.get("needs") or {})
    return {"met": met, "partial": partial, "missing": missing, "total": total,
            "score": (len(met) + 0.5 * len(partial)) / total if total else 0.0,
            "lead": [i for i, n in (profile.get("needs") or {}).items() if n == "lead"]}


def demand(repo: Repo) -> list[dict]:
    """For every item: how many profiles need it, and at what depth."""
    n = len(repo.profiles)
    rows = []
    for it in repo.sorted_items():
        levels = [p["needs"][it["id"]] for p in repo.profiles if it["id"] in (p.get("needs") or {})]
        share = len(levels) / n if n else 0.0
        hint = ""
        if n:
            if it.get("tier") == "extended" and share >= 0.5:
                hint = "consider Core"
            elif it.get("tier") == "core" and share == 0:
                hint = "no profile needs it"
        rows.append({"id": it["id"], "title": it["title"], "tier": it.get("tier"), "count": len(levels),
                     "share": share, "apply_or_lead": sum(1 for lv in levels if lv in ("apply", "lead")), "hint": hint})
    return rows


def markdown_report(repo: Repo, profile: dict) -> str:
    lines = [f"# Job profile: {profile.get('title')}", ""]
    if profile.get("fictional"):
        lines += ["> Illustrative example, not yet built from employer or recruiter input.", ""]
    ev = profile.get("evidence") or {}
    lines += [
        profile.get("summary", "").strip(), "",
        f"**Level:** {profile.get('level')} · **Status:** {profile.get('status')} · "
        f"**Sectors:** {', '.join(profile.get('sectors') or []) or '-'} · **Last reviewed:** {profile.get('last_reviewed')}  ",
        f"**Evidence:** {ev.get('employers_consulted', 0)} employers, {ev.get('recruiters_consulted', 0)} recruiters, "
        f"{ev.get('adverts_analysed', 0)} adverts" + (f"; standards: {', '.join(ev['standards'])}" if ev.get("standards") else "")
        + (f"  \n**Endorsed by:** {', '.join(profile['endorsed_by'])}" if profile.get("endorsed_by") else ""),
        "",
        "## What the role needs",
        "",
        "| Item | Title | Knowledge Area | Depth |",
        "|---|---|---|---|",
    ]
    for item_id, need in sorted((profile.get("needs") or {}).items(),
                                key=lambda kv: (-rank(kv[1]), kv[0])):
        it = repo.items.get(item_id, {})
        lines.append(f"| {item_id} | {it.get('title', '?')} | {it.get('ka', '?')} | {need} |")
    if profile.get("current_tools"):
        lines += ["", f"**Tools employers currently expect** (as of {profile.get('last_reviewed')}): "
                  + ", ".join(profile["current_tools"])]
    if repo.programmes:
        lines += ["", "## How programmes prepare for it", "",
                  "Taught items count as *aware*, assessed items as *apply*. *Lead* is developed at work, so assessing the item is the most a programme can show.",
                  "", "| Programme | Fit | Met | Lower depth | Missing |", "|---|---|---|---|---|"]
        for prog in repo.programmes:
            f = fit(repo, prog, profile)
            lines.append(f"| {repo.programme_label(prog)} | {f['score']:.0%} | {len(f['met'])} of {f['total']} | "
                         f"{', '.join(f'{i} ({h} of {n})' for i, n, h in f['partial']) or '-'} | "
                         f"{', '.join(i for i, _ in f['missing']) or '-'} |")
    return "\n".join(lines) + "\n"
