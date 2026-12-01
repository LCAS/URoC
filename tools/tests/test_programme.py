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
