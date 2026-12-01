from pathlib import Path

from uroc.model import load_repo
from uroc.profiles import demand, fit, markdown_report

ROOT = Path(__file__).resolve().parents[2]


def setup():
    repo = load_repo(ROOT)
    prog = next(p for p in repo.programmes if p.get("fictional"))
    prof = next(p for p in repo.profiles if p["id"] == "profile-field-robotics-engineer")
    return repo, prog, prof


def test_fit_finds_missing_items():
    repo, prog, prof = setup()
    f = fit(repo, prog, prof)
    missing = [i for i, _ in f["missing"]]
    assert "SYS-4.1" in missing and "SWE-4.1" in missing
    assert 0 < f["score"] < 1


def test_taught_counts_as_lower_depth(repo_copy):
    import yaml
    p = repo_copy / "profiles/profile-field-robotics-engineer.yaml"
    data = yaml.safe_load(p.read_text())
    data["needs"]["AIE-1.3"] = "apply"  # the example programme only teaches AIE-1.3
    p.write_text(yaml.safe_dump(data, sort_keys=False))
    repo = load_repo(repo_copy)
    prog = next(x for x in repo.programmes if x.get("fictional"))
    prof = next(x for x in repo.profiles if x["id"] == "profile-field-robotics-engineer")
    assert ("AIE-1.3", "apply", "aware") in fit(repo, prog, prof)["partial"]


def test_demand_counts_profiles():
    repo, _, _ = setup()
    rows = {r["id"]: r for r in demand(repo)}
    assert rows["SWE-3.2"]["count"] == len(repo.profiles)


def test_report_mentions_programme():
    repo, _, prof = setup()
    assert "Example University" in markdown_report(repo, prof) or "worked example" in markdown_report(repo, prof)
