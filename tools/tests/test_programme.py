from pathlib import Path

from uroc.model import load_repo
from uroc.programme import analyse, markdown_report

ROOT = Path(__file__).resolve().parents[2]


def example():
    repo = load_repo(ROOT)
    prog = next(p for p in repo.programmes if p.get("fictional"))
    return repo, prog


def test_example_has_gaps():
    repo, prog = example()
    res = analyse(repo, prog)
    assert res["core"]
    assert "AIE-1.3" in res["taught_only"]
    assert "SYS-4.1" in res["missing"]


def test_report_contains_matrix():
    repo, prog = example()
    text = markdown_report(repo, prog)
    assert "Evidence matrix" in text
    assert "| ROB2001 |" in text


def test_report_names_institution_and_links_programme():
    repo = load_repo(ROOT)
    prog = next(p for p in repo.programmes if p.get("url"))
    text = markdown_report(repo, prog)
    assert repo.institution(prog)["name"] in text
    assert prog["url"] in text


def test_programme_label_includes_institution():
    repo, prog = example()
    assert repo.programme_label(prog).endswith(", Example University")


def test_site_programme_list_links_to_reports(tmp_path):
    import re

    from uroc.render import build_site_source

    repo = load_repo(ROOT)
    out = build_site_source(repo, tmp_path / "site")
    page = (out / "mappings" / "programmes.md").read_text()
    targets = re.findall(r"\]\(([^)#]+)\)", page)
    assert not [t for t in targets if t.endswith(".yaml")]
    for p in repo.programmes:
        assert f"report-{p['_path'].stem}.md" in targets
        assert (out / "mappings" / f"report-{p['_path'].stem}.md").exists()


def test_outcome_status_respects_optional_modules():
    from uroc.programme import outcome_status

    prog = {"modules": [{"code": "M1"}, {"code": "M2", "compulsory": False}, {"code": "M3"}]}
    rows = [("M1", {"X1": "A", "X2": "a"}), ("M2", {"X3": "A", "X1": "A"}), ("M3", {"X4": "T"})]
    status = outcome_status(prog, ["X1", "X2", "X3", "X4", "X5"], rows)
    assert status == {"X1": "met", "X2": "supporting", "X3": "optional", "X4": "taught", "X5": "none"}


def test_report_flags_optional_modules():
    repo, prog = example()
    text = markdown_report(repo, prog)
    assert "*(optional)*" in text
    assert "Assessed only in optional modules: C17" in text


def test_site_cross_ka_requires_link_to_other_pages(tmp_path):
    from uroc.render import build_site_source

    repo = load_repo(ROOT)
    out = build_site_source(repo, tmp_path / "site")
    page = (out / "bok" / "AIE.md").read_text()
    assert "[SWE-1.1](SWE.md#swe-1-1 " in page
    assert "[AIE-1.1](#aie-1-1 " in page


def test_crosswalk_coverage_links_items_in_repo_and_site(tmp_path):
    from uroc.generate import framework_coverage
    from uroc.render import build_site_source

    repo = load_repo(ROOT)
    assert "[SYS-4.1](../../bok/SYS/items/SYS-4.1.yaml)" in framework_coverage(repo)
    out = build_site_source(repo, tmp_path / "site")
    page = (out / "mappings" / "crosswalks.md").read_text()
    assert "[SYS-4.1](../bok/SYS.md#sys-4-1 " in page
    assert ".yaml)" not in page.split("Coverage of each framework")[-1]


def test_site_item_links_show_title_on_hover(tmp_path):
    import re

    from uroc.render import build_site_source

    repo = load_repo(ROOT)
    out = build_site_source(repo, tmp_path / "site")
    title = repo.items["SWE-1.1"]["title"]
    assert f'[SWE-1.1](SWE.md#swe-1-1 "{title}")' in (out / "bok" / "AIE.md").read_text()
    untitled = [m.group(0) for f in out.rglob("*.md")
                for m in re.finditer(r"\[[A-Z]{2,4}-\d+\.\d+\]\([^)\s]+\)", f.read_text())]
    assert untitled == []


def test_report_covers_every_framework_declared_first():
    repo, prog = example()
    text = markdown_report(repo, prog)
    names = [repo.frameworks[f]["name"] for f in ("ahep4", "cs2023", "st1317")]
    positions = [text.index(f"## Evidence matrix: {n}") for n in names]
    assert positions[0] == min(positions)  # ahep4 is declared by the example
    assert "For reference: not declared" in text


def test_programme_list_has_coverage_per_framework():
    from uroc.generate import programme_list

    repo, prog = example()
    table = programme_list(repo)
    assert "| AHEP4 | CS2023 | ST1317 |" in table
    assert "**7 of 18**" in table
