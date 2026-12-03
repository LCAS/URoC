from pathlib import Path

import yaml

from uroc.cli import COMMANDS
from uroc.generate import generate
from uroc.model import load_repo
from uroc.validate import run_all

ROOT = Path(__file__).resolve().parents[2]


def errors(root):
    return [f for f in run_all(load_repo(root), COMMANDS) if f.level == "error"]


def edit_item(root, item_id, **changes):
    ka = item_id.split("-")[0]
    path = root / "bok" / ka / "items" / f"{item_id}.yaml"
    data = yaml.safe_load(path.read_text())
    data.update(changes)
    path.write_text(yaml.safe_dump(data, sort_keys=False))
    return path


def messages(root):
    return " | ".join(f.message for f in errors(root))


def test_repository_is_valid():
    assert errors(ROOT) == []


def test_generated_content_is_current():
    assert generate(load_repo(ROOT), check=True) == []


def test_unknown_prerequisite(repo_copy):
    edit_item(repo_copy, "SWE-3.2", requires=["SWE-9.9"])
    assert "unknown item SWE-9.9" in messages(repo_copy)


def test_prerequisite_cycle(repo_copy):
    edit_item(repo_copy, "SWE-1.1", requires=["SWE-3.2"])
    assert "prerequisite cycle" in messages(repo_copy)


def test_file_name_must_match_id(repo_copy):
    src = repo_copy / "bok/SWE/items/SWE-1.1.yaml"
    src.rename(src.with_name("SWE-1.9.yaml"))
    assert "file name must match the id" in messages(repo_copy)


def test_unknown_concept(repo_copy):
    edit_item(repo_copy, "SIM-1.1", concepts=["teleportation"])
    assert "unknown concept 'teleportation'" in messages(repo_copy)


def test_schema_rejects_bad_tier(repo_copy):
    edit_item(repo_copy, "KIN-1.1", tier="essential")
    assert "schema: tier" in messages(repo_copy)


def test_deprecated_needs_replacement(repo_copy):
    edit_item(repo_copy, "PRO-1.1", status="deprecated")
    assert "deprecated items need replaced_by" in messages(repo_copy)


def test_crosswalk_unknown_outcome(repo_copy):
    p = repo_copy / "mappings/crosswalks/bok-ahep4.csv"
    p.write_text(p.read_text() + "SWE-1.1,C99,primary,made up\n")
    assert "unknown ahep4 outcome 'C99'" in messages(repo_copy)


def test_programme_unknown_item(repo_copy):
    p = repo_copy / "mappings/programmes/example-university-beng-robotics.yaml"
    data = yaml.safe_load(p.read_text())
    data["modules"][0]["covers"]["XYZ-1.1"] = "taught"
    p.write_text(yaml.safe_dump(data, sort_keys=False))
    assert "unknown item XYZ-1.1" in messages(repo_copy)


def edit_example_programme(root, **changes):
    p = root / "mappings/programmes/example-university-beng-robotics.yaml"
    data = yaml.safe_load(p.read_text())
    data.update(changes)
    p.write_text(yaml.safe_dump(data, sort_keys=False))


def test_programme_unknown_institution(repo_copy):
    edit_example_programme(repo_copy, institution="nowhere-university")
    assert "unknown institution 'nowhere-university'" in messages(repo_copy)


def test_programme_institution_must_be_an_id(repo_copy):
    edit_example_programme(repo_copy, institution="Example University")
    assert "schema: institution" in messages(repo_copy)


def test_fictional_programme_needs_fictional_institution(repo_copy):
    edit_example_programme(repo_copy, institution="university-of-lincoln")
    assert "fictional programmes belong to fictional institutions" in messages(repo_copy)


def test_programme_url_must_be_a_string(repo_copy):
    edit_example_programme(repo_copy, url=42)
    assert "schema: url" in messages(repo_copy)


def test_duplicate_institution_id(repo_copy):
    p = repo_copy / "mappings/institutions.yaml"
    data = yaml.safe_load(p.read_text())
    data["institutions"].append(dict(data["institutions"][0]))
    p.write_text(yaml.safe_dump(data, sort_keys=False))
    assert "duplicate institution id example-university" in messages(repo_copy)


def test_missing_ka_readme(repo_copy):
    (repo_copy / "bok/CTRL/README.md").unlink()
    assert "every Knowledge Area needs a README.md" in messages(repo_copy)


def test_unregistered_ka_folder(repo_copy):
    (repo_copy / "bok/XYZ/items").mkdir(parents=True)
    assert "not a registered Knowledge Area" in messages(repo_copy)


def test_docs_reference_missing_path(repo_copy):
    p = repo_copy / "AGENTS.md"
    p.write_text(p.read_text() + "\nSee `bok/NOPE/README.md` and run `make frobnicate` or `uroc dance`.\n")
    msg = messages(repo_copy)
    assert "`bok/NOPE/README.md`" in msg
    assert "make frobnicate" in msg
    assert "uroc dance" in msg


def test_stale_generated_content_detected(repo_copy):
    edit_item(repo_copy, "SWE-1.1", title="A changed title")
    stale = generate(load_repo(repo_copy), check=True)
    assert "bok/SWE/README.md" in stale


def test_shared_rules_are_synced(repo_copy):
    p = repo_copy / "AGENTS.md"
    p.write_text(p.read_text().replace("Data is the source of truth.", "Data is the single source of truth."))
    stale = generate(load_repo(repo_copy), check=True)
    assert "CLAUDE.md" in stale and ".github/copilot-instructions.md" in stale
    generate(load_repo(repo_copy))
    assert "single source of truth" in (repo_copy / "CLAUDE.md").read_text()


def test_profile_unknown_item(repo_copy):
    p = repo_copy / "profiles/profile-field-robotics-engineer.yaml"
    data = yaml.safe_load(p.read_text())
    data["needs"]["XYZ-9.9"] = "apply"
    p.write_text(yaml.safe_dump(data, sort_keys=False))
    assert "needs unknown item XYZ-9.9" in messages(repo_copy)


def test_fictional_profile_cannot_be_validated(repo_copy):
    p = repo_copy / "profiles/profile-robotics-software-engineer.yaml"
    data = yaml.safe_load(p.read_text())
    data["status"] = "validated"
    p.write_text(yaml.safe_dump(data, sort_keys=False))
    msg = messages(repo_copy)
    assert "fictional profile cannot be validated" in msg
    assert "at least two employers" in msg


def test_profile_bad_depth(repo_copy):
    p = repo_copy / "profiles/profile-field-robotics-engineer.yaml"
    data = yaml.safe_load(p.read_text())
    data["needs"]["SWE-1.1"] = "expert"
    p.write_text(yaml.safe_dump(data, sort_keys=False))
    assert "schema: needs/SWE-1.1" in messages(repo_copy)


def test_validate_json_output(repo_copy, capsys):
    import json as _json

    from uroc.cli import main
    edit_item(repo_copy, "SWE-3.2", requires=["SWE-9.9"])
    code = main(["--root", str(repo_copy), "validate", "--format", "json"])
    data = _json.loads(capsys.readouterr().out)
    assert code == 1
    assert any("SWE-9.9" in f["message"] and f["path"].endswith("SWE-3.2.yaml") for f in data["findings"])


def warnings(root):
    return " | ".join(f.message for f in run_all(load_repo(root), COMMANDS) if f.level == "warning")


def test_framework_coverage_warns_on_outcomes_without_core_evidence(repo_copy):
    path = repo_copy / "mappings" / "crosswalks" / "bok-ahep4.csv"
    path.write_text("\n".join(line for line in path.read_text().splitlines() if ",C9," not in line) + "\n")
    msg = warnings(repo_copy)
    assert "have no primary mapping from a Core item" in msg
    assert "C9" in msg


def test_framework_coverage_ignores_extended_items(repo_copy):
    path = repo_copy / "mappings" / "crosswalks" / "bok-ahep4.csv"
    rows = [line for line in path.read_text().splitlines() if ",C18," not in line]
    path.write_text("\n".join(rows) + "\nOPS-1.1,C18,primary,test row from an extended item\n")
    assert "C18" in warnings(repo_copy).split("primary mapping from a Core item")[-1]


def test_framework_coverage_unknown_framework(repo_copy):
    path = repo_copy / "mappings" / "coverage-rules.yaml"
    data = yaml.safe_load(path.read_text())
    data["framework_coverage"] = {"no-such-fw": {"every_outcome": "primary"}}
    path.write_text(yaml.safe_dump(data))
    assert "unknown framework 'no-such-fw'" in messages(repo_copy)
