"""Command-line interface: `uroc <command>` (or `python -m uroc <command>`)."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

from . import generate as gen
from . import render
from .model import load_repo
from .programme import markdown_report
from .validate import run_all

COMMANDS = ["validate", "generate", "programme", "profile", "report", "site", "stats"]


def _root(args) -> Path:
    return Path(args.root).resolve()


def cmd_validate(args) -> int:
    repo = load_repo(_root(args))
    findings = run_all(repo, COMMANDS)
    style = args.format or ("github" if os.environ.get("GITHUB_ACTIONS") else "text")
    errors = [f for f in findings if f.level == "error"]
    warnings = [f for f in findings if f.level == "warning"]
    if style == "json":
        print(json.dumps({"items": len(repo.items), "knowledge_areas": len(repo.kas),
                          "findings": [vars(f) for f in errors + warnings]}, indent=1))
        return 1 if errors or (args.strict and warnings) else 0
    for f in errors + warnings:
        print(f.format(style))
    print(f"\n{len(repo.items)} items in {len(repo.kas)} Knowledge Areas checked: "
          f"{len(errors)} error(s), {len(warnings)} warning(s).")
    if errors or (args.strict and warnings):
        return 1
    return 0


def cmd_generate(args) -> int:
    repo = load_repo(_root(args))
    try:
        stale = gen.generate(repo, check=args.check)
    except gen.MarkerError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if args.check:
        if stale:
            print("Generated content is out of date in:")
            for s in stale:
                print(f"  {s}")
            print("\nRun `make generate` and commit the result (CI can also do this for you, see docs/ci.md).")
            return 1
        print("Generated content is up to date.")
        return 0
    print("Updated: " + (", ".join(stale) if stale else "nothing, already up to date"))
    return 0


def cmd_programme(args) -> int:
    repo = load_repo(_root(args))
    targets = [Path(p).resolve() for p in args.files] if args.files else [p["_path"] for p in repo.programmes]
    out_dir = Path(args.out) if args.out else None
    status = 0
    for prog in repo.programmes:
        if prog["_path"] not in targets:
            continue
        text = markdown_report(repo, prog)
        if out_dir:
            out_dir.mkdir(parents=True, exist_ok=True)
            dest = out_dir / f"programme-{prog['_path'].stem}.md"
            dest.write_text(text, encoding="utf-8")
            print(f"wrote {dest}")
        else:
            print(text)
    return status


def cmd_profile(args) -> int:
    from .profiles import markdown_report as profile_report
    repo = load_repo(_root(args))
    targets = [Path(p).resolve() for p in args.files] if args.files else [p["_path"] for p in repo.profiles]
    out_dir = Path(args.out) if args.out else None
    for prof in repo.profiles:
        if prof["_path"] not in targets:
            continue
        text = profile_report(repo, prof)
        if out_dir:
            out_dir.mkdir(parents=True, exist_ok=True)
            dest = out_dir / f"{prof['id']}.md"
            dest.write_text(text, encoding="utf-8")
            print(f"wrote {dest}")
        else:
            print(text)
    return 0


def cmd_report(args) -> int:
    repo = load_repo(_root(args))
    written = render.build_report(repo, Path(args.out), pdf=not args.no_pdf)
    for w in written:
        print(f"wrote {w}")
    return 0


def cmd_site(args) -> int:
    repo = load_repo(_root(args))
    out = render.build_site_source(repo, Path(args.out))
    print(f"staged site source in {out}")
    return 0


def cmd_stats(args) -> int:
    repo = load_repo(_root(args))
    print(gen.stats_block(repo))
    return 0


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="uroc", description="Tools for the URoC Body of Knowledge repository.")
    p.add_argument("--root", default=".", help="repository root (default: current directory)")
    sub = p.add_subparsers(dest="command", required=True)

    s = sub.add_parser("validate", help="check schemas, references and consistency")
    s.add_argument("--strict", action="store_true", help="treat warnings as errors")
    s.add_argument("--format", choices=["text", "github", "json"], help="output style (default: github in Actions; json for editors)")
    s.set_defaults(func=cmd_validate)

    s = sub.add_parser("generate", help="update generated indexes, diagrams and agent rules")
    s.add_argument("--check", action="store_true", help="only report stale files, exit 1 if any")
    s.set_defaults(func=cmd_generate)

    s = sub.add_parser("programme", help="coverage and evidence-matrix report for programme mappings")
    s.add_argument("files", nargs="*", help="programme YAML files (default: all)")
    s.add_argument("--out", help="write Markdown reports to this directory instead of stdout")
    s.set_defaults(func=cmd_programme)

    s = sub.add_parser("profile", help="job profile reports: needs and programme fit")
    s.add_argument("files", nargs="*", help="profile YAML files (default: all)")
    s.add_argument("--out", help="write Markdown reports to this directory instead of stdout")
    s.set_defaults(func=cmd_profile)

    s = sub.add_parser("report", help="build the BoK and programme reports (Markdown, HTML, PDF)")
    s.add_argument("--out", default="build/report", help="output directory")
    s.add_argument("--no-pdf", action="store_true", help="skip PDF rendering")
    s.set_defaults(func=cmd_report)

    s = sub.add_parser("site", help="stage Markdown for the MkDocs site")
    s.add_argument("--out", default="build/site_src", help="output directory")
    s.set_defaults(func=cmd_site)

    s = sub.add_parser("stats", help="print summary statistics")
    s.set_defaults(func=cmd_stats)

    args = p.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
