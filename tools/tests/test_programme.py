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
