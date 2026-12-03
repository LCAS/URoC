"""Render the Body of Knowledge as Markdown, HTML and PDF, and stage the docs site.

The PDF is produced by printing a self-contained HTML page with headless
Chromium (Playwright), so Mermaid diagrams render exactly as on GitHub.
Mermaid comes from node_modules (run `npm ci` once).
"""

from __future__ import annotations

import datetime as dt
import html
import os
import re
import shutil
from pathlib import Path

import markdown as md

from . import generate as gen
from .model import Repo
from .programme import markdown_report

MERMAID_JS = Path("node_modules/mermaid/dist/mermaid.min.js")
FENCE_RE = re.compile(r"```mermaid\n(.*?)```", re.S)


# Item links in the generated crosswalk coverage table (relative to mappings/crosswalks/README.md)
CROSSWALK_ITEM_LINK = re.compile(r"\(\.\./\.\./bok/([A-Z]{2,4})/items/([A-Z]{2,4}-\d+\.\d+)\.yaml\)")


# A Markdown link whose text is an item id and that has no title yet
ITEM_LINK = re.compile(r"\[([A-Z]{2,4}-\d+\.\d+)\]\(([^)\s\"]+)\)")


def add_item_titles(repo: Repo, text: str) -> str:
    """Give every link to an item its full title, shown when the mouse hovers over it."""
    def sub(m: re.Match) -> str:
        it = repo.items.get(m.group(1))
        if not it:
            return m.group(0)
        return f'[{m.group(1)}]({m.group(2)} "{it["title"].replace(chr(34), chr(39))}")'
    return ITEM_LINK.sub(sub, text)


def anchor(item_id: str) -> str:
    return item_id.lower().replace(".", "-")


def item_link(item_id: str, from_ka: str | None = None) -> str:
    """Link target for an item: same-page anchor, or the other Knowledge Area's page on the site."""
    ka = item_id.split("-")[0]
    if from_ka is None or ka == from_ka:
        return f"#{anchor(item_id)}"
    return f"{ka}.md#{anchor(item_id)}"


def item_markdown(repo: Repo, it: dict, level: int = 3, per_ka_pages: bool = False) -> str:
    """One item as Markdown. per_ka_pages: links to other KAs point at their own pages (website)."""
    from_ka = it["ka"] if per_ka_pages else None
    h = "#" * level
    lines = [f"{h} {it['id']}: {it['title']} {{#{anchor(it['id'])}}}", ""]
    meta = f"*Tier:* {it.get('tier')} · *Status:* {it.get('status')} · *Since:* {it.get('since')}"
    lines += [meta, "", f"**Outcome.** {it.get('outcome', '').strip()}", ""]
    if it.get("evidenced_by"):
        lines += [f"**Evidenced by.** {it['evidenced_by'].strip()}", ""]
    if it.get("example_assessment"):
        lines += [f"**Example assessment.** {it['example_assessment'].strip()}", ""]
    if it.get("indicative_content"):
        lines += ["**Indicative content.**", ""] + [f"- {c}" for c in it["indicative_content"]] + [""]
    facts = []
    if it.get("requires"):
        facts.append("Requires: " + ", ".join(f"[{r}]({item_link(r, from_ka)})" for r in it["requires"]))
    if it.get("concepts"):
        facts.append("Concepts: " + ", ".join(repo.concepts.get(c, {}).get("name", c) for c in it["concepts"]))
    if it.get("reference_implementation"):
        facts.append("Current reference implementation: " + ", ".join(it["reference_implementation"]))
    maps = repo.mappings_for(it["id"])
    for fw, rows in sorted(maps.items()):
        name = repo.frameworks.get(fw, {}).get("short_name", fw)
        facts.append(f"{name}: " + ", ".join(f"{r['outcome']} ({r['strength']})" for r in rows))
    labs = [lab for lab in repo.labs if it["id"] in (lab.get("covers") or [])]
    if labs:
        facts.append("Labs: " + ", ".join(lab["title"] for lab in labs))
    if it.get("replaced_by"):
        facts.append("Replaced by: " + ", ".join(it["replaced_by"]))
    lines += [f"- {f}" for f in facts] + [""]
    return "\n".join(lines)


def bok_markdown(repo: Repo, include_programmes: bool = True) -> str:
    today = dt.date.today().isoformat()
    parts = [
        f"# URoC: the UK Robotics Curriculum",
        "",
        f"Body of Knowledge, version {repo.version}, generated {today}.",
        "",
        "## Overview",
        "",
        gen.stats_block(repo),
        "",
        gen.ka_table(repo).replace("/README.md)", ")").replace("](", "](#ka-"),
        "",
        "### How the Knowledge Areas build on each other",
        "",
        "Edge labels count prerequisite links between items in different Knowledge Areas.",
        "",
        gen.ka_overview_graph(repo),
        "",
    ]
    for ka in repo.kas:
        items = repo.items_in(ka["code"])
        parts += [
            f"## {ka['code']}: {ka['name']} {{#ka-{ka['code']}}}",
            "",
            ka.get("summary", "").strip(),
            "",
            f"*Group:* {gen.GROUP_LABEL.get(ka.get('group'), ka.get('group'))} · *Tier:* {ka.get('tier')} · "
            f"*Maintainers:* {', '.join(ka.get('maintainers') or []) or 'vacant'}",
            "",
        ]
        if items:
            parts += [gen.ka_item_graph(repo, ka["code"]), ""]
            parts += [item_markdown(repo, it) for it in items]
        else:
            parts += ["_No items yet._", ""]
    parts += [
        "## Concept map",
        "",
        gen.concept_item_graph(repo),
        "",
        "## Framework coverage",
        "",
        "How many BoK items provide evidence for each outcome of the frameworks with crosswalks.",
        "",
        CROSSWALK_ITEM_LINK.sub(lambda m: f"(#{anchor(m.group(2))})",
                                gen.framework_coverage(repo).replace("### ", "### Framework: ")),
        "",
        "## Open labs",
        "",
        gen.lab_table(repo),
        "",
        gen.lab_gaps(repo),
        "",
    ]
    if repo.profiles:
        from .profiles import markdown_report as profile_report
        parts += ["## Job profiles", "", "Roles described in Body of Knowledge items, informed by employers and recruiters.", "",
                  gen.profile_table(repo).replace("](profile-", "](#profile-"), "", "### Demand for each item", "",
                  gen.item_demand(repo), ""]
        for prof in sorted(repo.profiles, key=lambda p: p["id"]):
            rep = profile_report(repo, prof)
            parts.append(re.sub(r"^(#+) ", lambda m: "#" * (len(m.group(1)) + 2) + " ", rep, flags=re.M))
    if include_programmes and repo.programmes:
        parts += ["## Programme mappings", ""]
        for p in repo.programmes:
            rep = markdown_report(repo, p)
            parts.append(re.sub(r"^(#+) ", lambda m: "#" * (len(m.group(1)) + 2) + " ", rep, flags=re.M))
    return add_item_titles(repo, "\n".join(parts))


def markdown_to_html(text: str, title: str, mermaid_js: str | None) -> str:
    blocks = []

    def stash(m):
        blocks.append(m.group(1))
        return f"\n\nMERMAIDBLOCK{len(blocks) - 1}\n\n"

    text = FENCE_RE.sub(stash, text)
    body = md.markdown(text, extensions=["tables", "attr_list", "fenced_code", "sane_lists", "toc"])
    for i, b in enumerate(blocks):
        body = body.replace(f"<p>MERMAIDBLOCK{i}</p>", f'<pre class="mermaid">{html.escape(b)}</pre>')
    script = ""
    if mermaid_js:
        script = (f"<script>{mermaid_js}</script>\n<script>\n"
                  "mermaid.initialize({startOnLoad:false, theme:'neutral', flowchart:{htmlLabels:true}});\n"
                  "window.__mermaidDone=false;\n"
                  "mermaid.run({querySelector:'.mermaid'}).then(()=>{window.__mermaidDone=true})"
                  ".catch(e=>{document.body.insertAdjacentHTML('afterbegin','<p class=err>Mermaid error: '+e+'</p>');window.__mermaidDone=true});\n"
                  "</script>")
    css = """
    @page { size: A4; margin: 18mm 16mm 20mm 16mm; }
    body { font-family: 'Helvetica Neue', Arial, sans-serif; font-size: 10.5pt; color: #1b1b1b; line-height: 1.45; }
    h1 { color: #002D5F; font-size: 22pt; border-bottom: 3px solid #0096FF; padding-bottom: 4px; }
    h2 { color: #002D5F; font-size: 15pt; margin-top: 1.6em; border-bottom: 1px solid #cfd8e3; break-before: auto; }
    h3 { color: #002D5F; font-size: 11.5pt; margin-top: 1.2em; break-after: avoid; }
    table { border-collapse: collapse; width: 100%; margin: 0.6em 0; font-size: 9pt; }
    th, td { border: 1px solid #cfd8e3; padding: 3px 6px; text-align: left; vertical-align: top; }
    th { background: #E8EFF7; }
    pre.mermaid { background: none; text-align: center; break-inside: avoid; }
    pre.mermaid svg { max-width: 100%; height: auto; max-height: 230mm; }
    code { font-size: 9pt; background: #f2f4f7; padding: 0 2px; }
    blockquote { border-left: 3px solid #0096FF; margin-left: 0; padding-left: 10px; color: #444; }
    a { color: #0063a8; text-decoration: none; }
    .err { color: #b00020; font-weight: bold; }
    """
    return (f"<!doctype html><html lang='en-GB'><head><meta charset='utf-8'><title>{html.escape(title)}</title>"
            f"<style>{css}</style></head><body>{body}{script}</body></html>")


def load_mermaid(root: Path) -> str:
    p = root / MERMAID_JS
    if not p.exists():
        raise SystemExit(f"Mermaid not found at {MERMAID_JS}. Run `npm ci` in the repository root first.")
    return p.read_text(encoding="utf-8")


def html_to_pdf(html_path: Path, pdf_path: Path, title: str) -> None:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError as exc:  # pragma: no cover
        raise SystemExit("Playwright is needed for PDF output: pip install -e '.[pdf]' && playwright install chromium") from exc
    footer = ("<div style='font-size:8px;width:100%;padding:0 16mm;color:#666;display:flex;justify-content:space-between'>"
              f"<span>{html.escape(title)}</span><span><span class='pageNumber'></span> / <span class='totalPages'></span></span></div>")
    with sync_playwright() as p:
        # UROC_CHROMIUM lets you use an existing Chromium instead of Playwright's download
        exe = os.environ.get("UROC_CHROMIUM")
        browser = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
        page = browser.new_page()
        page.goto(html_path.resolve().as_uri())
        page.wait_for_function("window.__mermaidDone === true", timeout=120_000)
        page.pdf(path=str(pdf_path), format="A4", print_background=True, display_header_footer=True,
                 header_template="<span></span>", footer_template=footer,
                 margin={"top": "16mm", "bottom": "18mm", "left": "14mm", "right": "14mm"})
        browser.close()


def build_report(repo: Repo, out_dir: Path, pdf: bool = True) -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    mermaid_js = load_mermaid(repo.root)
    written = []
    jobs = [("uroc-bok", f"URoC Body of Knowledge v{repo.version}", bok_markdown(repo))]
    for p in repo.programmes:
        jobs.append((f"programme-{p['_path'].stem}", f"Programme mapping: {p.get('programme')}", markdown_report(repo, p)))
    for stem, title, text in jobs:
        md_path = out_dir / f"{stem}.md"
        md_path.write_text(text, encoding="utf-8")
        html_path = out_dir / f"{stem}.html"
        html_path.write_text(markdown_to_html(text, title, mermaid_js), encoding="utf-8")
        written += [md_path, html_path]
        if pdf:
            pdf_path = out_dir / f"{stem}.pdf"
            html_to_pdf(html_path, pdf_path, title)
            written.append(pdf_path)
    return written


# --------------------------------------------------------------------------
def build_site_source(repo: Repo, out: Path) -> Path:
    """Stage Markdown for MkDocs: hand-written docs plus generated BoK pages."""
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    for f in (repo.root / "docs").glob("*.md"):
        if f.name != "README.md":
            shutil.copy(f, out / f.name)
    ext_readme = repo.root / "tooling" / "vscode-uroc" / "README.md"
    if ext_readme.exists():
        shutil.copy(ext_readme, out / "vscode-extension.md")
    (out / "bok").mkdir()
    bok_index = (repo.root / "bok" / "README.md").read_text(encoding="utf-8")
    (out / "bok" / "index.md").write_text(bok_index.replace("/README.md)", ".md)"), encoding="utf-8")
    shutil.copy(repo.root / "bok" / "concepts.md", out / "bok" / "concepts.md")
    for ka in repo.kas:
        readme = repo.root / "bok" / ka["code"] / "README.md"
        text = readme.read_text(encoding="utf-8") if readme.exists() else f"# {ka['code']}\n"
        text = re.sub(r"\(items/([A-Z]{2,4}-\d+\.\d+)\.yaml\)", lambda m: f"(#{anchor(m.group(1))})", text)
        text = text.replace("](../", "](../")
        details = "\n".join(item_markdown(repo, it, per_ka_pages=True) for it in repo.items_in(ka["code"]))
        (out / "bok" / f"{ka['code']}.md").write_text(text + "\n\n## Item details\n\n" + details, encoding="utf-8")
    (out / "mappings").mkdir()
    for sub in ("frameworks", "crosswalks", "programmes"):
        src = repo.root / "mappings" / sub / "README.md"
        text = src.read_text(encoding="utf-8")
        if sub == "programmes":
            # programme YAML files are not published; link to their generated reports instead
            stems = {p["_path"].stem for p in repo.programmes}
            text = re.sub(r"\]\(([a-z0-9-]+)\.yaml\)",
                          lambda m: f"](report-{m.group(1)}.md)" if m.group(1) in stems else m.group(0), text)
        if sub == "crosswalks":
            text = CROSSWALK_ITEM_LINK.sub(lambda m: f"(../bok/{m.group(1)}.md#{anchor(m.group(2))})", text)
        (out / "mappings" / f"{sub}.md").write_text(text, encoding="utf-8")
    for p in repo.programmes:
        (out / "mappings" / f"report-{p['_path'].stem}.md").write_text(markdown_report(repo, p), encoding="utf-8")
    if repo.profiles:
        from .profiles import markdown_report as profile_report
        (out / "profiles").mkdir()
        idx = (repo.root / "profiles" / "README.md").read_text(encoding="utf-8")
        (out / "profiles" / "index.md").write_text(re.sub(r"\]\((profile-[a-z0-9-]+)\.yaml\)", r"](\1.md)", idx), encoding="utf-8")
        for prof in repo.profiles:
            (out / "profiles" / f"{prof['id']}.md").write_text(profile_report(repo, prof), encoding="utf-8")
    for area in ("scope", "labs", "patterns"):
        (out / area).mkdir()
        for f in (repo.root / area).rglob("*.md"):
            dest = out / area / ("index.md" if f.name == "README.md" and f.parent.name == area else f.relative_to(repo.root / area))
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(f, dest)
    for page in out.rglob("*.md"):
        text = page.read_text(encoding="utf-8")
        titled = add_item_titles(repo, text)
        if titled != text:
            page.write_text(titled, encoding="utf-8")
    return out
