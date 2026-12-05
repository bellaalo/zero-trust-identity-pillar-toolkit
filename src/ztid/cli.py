"""Command line for the Identity pillar reference toolkit."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from ztid import __version__
from ztid.catalog import load_mappings, load_pillar
from ztid.model import KIND_LABELS, stage_label
from ztid.questionnaire import QuestionnaireError, load_questionnaire
from ztid.render import build_report, render_html, render_markdown
from ztid.template import render_template


def main(argv: list[str] | None = None) -> int:
    parser = _parser()
    args = parser.parse_args(argv)
    try:
        return args.handler(args)
    except QuestionnaireError as exc:
        print("Questionnaire is not valid.", file=sys.stderr)
        for error in exc.errors:
            print(f"- {error}", file=sys.stderr)
        return 2
    except OSError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ztid",
        description=(
            "Score a CISA ZTMM v2.0 Identity-pillar self-assessment and write a "
            "reference report. This is not an official CISA, NIST, or OMB tool."
        ),
    )
    parser.add_argument("--version", action="version", version=f"ztid {__version__}")
    commands = parser.add_subparsers(dest="command", required=True)

    init = commands.add_parser("init", help="write a blank questionnaire")
    init.add_argument("-o", "--output", type=Path, required=True)
    init.add_argument("--force", action="store_true", help="overwrite an existing file")
    init.set_defaults(handler=_init)

    validate = commands.add_parser("validate", help="check a questionnaire file")
    validate.add_argument("path", type=Path)
    validate.set_defaults(handler=_validate)

    assess = commands.add_parser("assess", help="score a questionnaire and write a report")
    assess.add_argument("path", type=Path)
    assess.add_argument(
        "--format",
        choices=("md", "html", "both"),
        default="md",
        help="report format (default: md)",
    )
    assess.add_argument(
        "--output",
        type=Path,
        help="file or directory. Required when --format is both and stdout is not a single file.",
    )
    assess.set_defaults(handler=_assess)

    criteria = commands.add_parser("criteria", help="show published stage statements")
    criteria.add_argument("function", nargs="?", help="function id, or omit for all")
    criteria.set_defaults(handler=_criteria)

    mappings = commands.add_parser("mappings", help="show a crosswalk table")
    mappings.add_argument(
        "--framework",
        choices=("nist-800-53", "nist-800-207", "omb-m-22-09"),
        default="nist-800-53",
    )
    mappings.add_argument("--function", help="limit NIST rows to one function id")
    mappings.set_defaults(handler=_mappings)
    return parser


def _init(args: argparse.Namespace) -> int:
    if args.output.exists() and not args.force:
        print(f"refusing to overwrite {args.output}; pass --force", file=sys.stderr)
        return 2
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(render_template(), encoding="utf-8")
    print(f"wrote {args.output}")
    return 0


def _validate(args: argparse.Namespace) -> int:
    questionnaire = load_questionnaire(args.path)
    count = sum(len(item.responses) for item in questionnaire.functions.values())
    label = "fictional sample" if questionnaire.metadata.fictional else "not marked fictional"
    print(
        f"valid: {questionnaire.metadata.organization_name} "
        f"({label}), {count} indicator answers, date {questionnaire.metadata.assessment_date}"
    )
    return 0


def _assess(args: argparse.Namespace) -> int:
    questionnaire = load_questionnaire(args.path)
    report = build_report(questionnaire)
    formats = ("md", "html") if args.format == "both" else (args.format,)
    if args.output is None:
        if len(formats) != 1:
            print("--output is required when --format is both", file=sys.stderr)
            return 2
        text = render_markdown(report) if formats[0] == "md" else render_html(report)
        sys.stdout.write(text)
        if not text.endswith("\n"):
            sys.stdout.write("\n")
        return 0
    destination = args.output
    if destination.suffix.lower() in {".md", ".html"}:
        if len(formats) != 1:
            print("a single output file cannot hold both formats", file=sys.stderr)
            return 2
        expected = ".md" if formats[0] == "md" else ".html"
        if destination.suffix.lower() != expected:
            print(f"{destination.name} does not match --format {formats[0]}", file=sys.stderr)
            return 2
        destination.parent.mkdir(parents=True, exist_ok=True)
        text = render_markdown(report) if formats[0] == "md" else render_html(report)
        destination.write_text(text, encoding="utf-8")
        print(f"wrote {destination}", file=sys.stderr)
        return 0
    destination.mkdir(parents=True, exist_ok=True)
    stem = _slug(questionnaire.metadata.organization_name)
    for fmt in formats:
        path = destination / f"{stem}.{fmt if fmt == 'html' else 'md'}"
        text = render_markdown(report) if fmt == "md" else render_html(report)
        path.write_text(text, encoding="utf-8")
        print(f"wrote {path}", file=sys.stderr)
    return 0


def _criteria(args: argparse.Namespace) -> int:
    pillar = load_pillar()
    selected = pillar.functions
    if args.function:
        try:
            selected = (pillar.function(args.function),)
        except KeyError:
            known = ", ".join(pillar.function_ids)
            print(f"unknown function {args.function}. Known ids: {known}", file=sys.stderr)
            return 2
    for function in selected:
        print(f"# {function.name}")
        print(f"id: {function.id}")
        print(KIND_LABELS[function.kind])
        print(function.summary)
        print()
        for stage in ("traditional", "initial", "advanced", "optimal"):
            print(f"## {stage_label(stage)}")
            print(function.criteria[stage])
            print()
            for indicator in function.indicators_for(stage):
                print(f"- `{indicator.id}` {indicator.prompt}")
            print()
        if function.reading_note:
            print(function.reading_note)
            print()
    return 0


def _mappings(args: argparse.Namespace) -> int:
    pillar = load_pillar()
    mappings = load_mappings()
    names = {item.id: item.name for item in pillar.functions}
    if args.function and args.function not in names:
        print(f"unknown function {args.function}", file=sys.stderr)
        return 2
    if args.framework == "nist-800-53":
        print("| Control | Title | Function |")
        print("| --- | --- | --- |")
        for control in mappings.controls:
            for link in control.links:
                if args.function and link.function != args.function:
                    continue
                print(f"| {control.id} | {control.title} | {names[link.function]} |")
        return 0
    if args.framework == "nist-800-207":
        for tenet in mappings.tenets:
            linked = [names[link.function] for link in tenet.links]
            if args.function and args.function not in {link.function for link in tenet.links}:
                continue
            print(f"Tenet {tenet.number}. {tenet.name}")
            print(tenet.statement)
            print("Functions: " + ", ".join(linked))
            print()
        return 0
    for action in mappings.m22_actions:
        print(f"## {action.title}")
        print(action.statement)
        print(action.citation)
        print()
    return 0


def _slug(name: str) -> str:
    cleaned = "".join(char.lower() if char.isalnum() else "-" for char in name)
    while "--" in cleaned:
        cleaned = cleaned.replace("--", "-")
    return cleaned.strip("-") or "assessment"


if __name__ == "__main__":
    raise SystemExit(main())
