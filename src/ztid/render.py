"""Markdown and HTML reports. Wording shared by both formats lives in helpers."""

from __future__ import annotations

import html
from dataclasses import dataclass
from pathlib import Path

from ztid import __version__
from ztid.catalog import controls_for, load_mappings, load_pillar, tenets_for
from ztid.crosswalk import crosswalk, status_label
from ztid.model import (
    KIND_LABELS,
    STAGES,
    CrosswalkResult,
    FunctionScore,
    Questionnaire,
    RoadmapItem,
    stage_label,
)
from ztid.roadmap import beyond_target, build_roadmap
from ztid.scoring import floor_stage, progress, score_questionnaire, stage_counts

REFERENCE_BANNER = (
    "Reference toolkit. Scores apply the published CISA Zero Trust Maturity Model "
    "Version 2.0 Identity descriptions to the answers in the questionnaire. They are "
    "not a CISA score, an OMB compliance determination, or a NIST control assessment. "
    "A listed NIST SP 800-53 control is related to the function. It is not a baseline "
    "selection, a tailoring decision, or evidence that the control is implemented."
)

METHODOLOGY = (
    "CISA does not publish a single numeric score for the Identity pillar. This toolkit "
    "does not invent one. It scores each Table 2 function on its own. The floor is the "
    "lowest function and is the constraint on the pillar, not an official pillar grade. "
    "A stage is achieved only when every indicator for that stage and every lower stage "
    "is answered yes. Partial does not satisfy an indicator. Indicators are capabilities "
    "a higher stage still has. Where a published sentence describes a limitation, such as "
    "on-premises stores only, the indicator does not require that limitation to remain. "
    "The roadmap moves one stage at a time, in three horizons: Foundation (Traditional or "
    "below), Enterprise baseline (Initial, moving toward Advanced), and Continuous identity "
    "(Advanced, moving toward Optimal). Inside a horizon, items with more stages left to "
    "the stated target come first, then items tied to an open M-22-09 action, then a fixed "
    "order that puts authentication, identity stores, and automation ahead of the functions "
    "that depend on them. Sequencing notes are toolkit heuristics, not CISA dependencies. "
    "The M-22-09 section is a crosswalk. Advanced authentication means phishing-resistant "
    "MFA has begun. It is not a coverage attestation."
)


@dataclass
class Report:
    questionnaire: Questionnaire
    scores: list[FunctionScore]
    crosswalk_results: list[CrosswalkResult]
    roadmap: list[RoadmapItem]
    floor: str
    counts: dict[str, int]
    beyond: list[FunctionScore]


def build_report(questionnaire: Questionnaire) -> Report:
    scores = score_questionnaire(questionnaire)
    results = crosswalk(questionnaire, scores)
    return Report(
        questionnaire=questionnaire,
        scores=scores,
        crosswalk_results=results,
        roadmap=build_roadmap(scores, results),
        floor=floor_stage(scores),
        counts=stage_counts(scores),
        beyond=beyond_target(scores),
    )


def fictional_banner(fictional: bool) -> str:
    if fictional:
        return (
            "FICTIONAL SAMPLE. This report was generated from invented input. "
            "It is not an assessment of any real agency, system, or person."
        )
    return (
        "The inputs were not marked fictional. This is still a reference result. "
        "Confirm every answer with evidence before it is used in a plan or an "
        "authorization package."
    )


def render_markdown(report: Report) -> str:
    meta = report.questionnaire.metadata
    lines: list[str] = [
        f"# Identity pillar self-assessment: {meta.organization_name}",
        "",
        f"> {fictional_banner(meta.fictional)}",
        "",
        f"> {REFERENCE_BANNER}",
        "",
        f"Toolkit version {__version__}. Assessment date {meta.assessment_date}.",
        "",
        "## Assessment",
        "",
    ]
    if meta.organizational_unit:
        lines.append(f"- Unit: {meta.organizational_unit}")
    if meta.assessor_role:
        lines.append(f"- Assessor role: {meta.assessor_role}")
    lines.append(f"- Scope: {meta.scope}")
    if meta.narrative:
        lines.append(f"- Note: {meta.narrative}")
    lines.extend(["", "## How to read the scores", "", METHODOLOGY, ""])
    lines.extend(_guiding_markdown())
    lines.extend(["## Summary", ""])
    lines.append(f"Constraining stage (lowest function): **{stage_label(report.floor)}**.")
    lines.append("")
    lines.append(_distribution(report))
    lines.append("")
    lines.extend(
        [
            "| Function | Kind | Achieved | Target | Toward the next stage |",
            "| --- | --- | --- | --- | --- |",
        ]
    )
    for score in report.scores:
        yes, partial, total = progress(score)
        if total == 0:
            toward = "Optimal reached"
        else:
            toward = f"{yes} of {total} yes, {partial} partial"
        lines.append(
            "| "
            + " | ".join(
                [
                    _cell(score.name),
                    _cell(KIND_LABELS[score.kind]),
                    _cell(stage_label(score.achieved)),
                    _cell(stage_label(score.target)),
                    _cell(toward),
                ]
            )
            + " |"
        )
    lines.extend(["", "## OMB M-22-09 identity crosswalk", ""])
    lines.append(
        "Statuses apply the rules in the toolkit data to this questionnaire. "
        "They are not an OMB determination."
    )
    lines.append("")
    lines.extend(
        [
            "| Action | Status | What the answers show |",
            "| --- | --- | --- |",
        ]
    )
    for item in report.crosswalk_results:
        lines.append(
            f"| {_cell(item.title)} | {_cell(status_label(item.status))} | {_cell(item.detail)} |"
        )
    lines.extend(["", "### How each action was read", ""])
    for item in report.crosswalk_results:
        lines.extend(
            [
                f"#### {item.title}",
                "",
                item.statement,
                "",
                f"Citation: {item.citation}",
                "",
                item.note,
                "",
            ]
        )
    lines.extend(["## Gaps to the next stage", ""])
    gap_found = False
    for score in report.scores:
        blocking = score.blocking_next()
        if not blocking or score.gap_to_target == 0 and score.achieved == "optimal":
            continue
        if score.gap_to_target == 0:
            continue
        gap_found = True
        destination = blocking[0].stage
        lines.append(
            f"### {score.name}: {stage_label(score.achieved)} to {stage_label(destination)}"
        )
        lines.append("")
        for item in blocking:
            lines.append(f"- `{item.id}` ({item.answer}): {item.prompt}")
        lines.append("")
    if not gap_found:
        lines.extend(["No function is short of its stated target.", ""])
    lines.extend(["## Roadmap", ""])
    lines.append(
        "Work is sequenced one stage at a time. Open M-22-09 actions are listed in "
        "the crosswalk above; items below name an action only when the action's rule "
        "is tied to that function."
    )
    lines.append("")
    if not report.roadmap:
        lines.extend(["No staged work remains against the stated targets.", ""])
    current_horizon = None
    for item in report.roadmap:
        if item.horizon != current_horizon:
            current_horizon = item.horizon
            lines.extend([f"### {item.horizon_rank}. {item.horizon}", ""])
        lines.extend(_roadmap_markdown(item))
    if report.beyond:
        lines.extend(["## Beyond the stated target", ""])
        lines.append(
            "These functions have reached the target recorded in the questionnaire "
            "and are not yet at Optimal. They are not in the work queue."
        )
        lines.append("")
        for score in report.beyond:
            spec = load_pillar().function(score.function_id)
            lines.append(
                f"- **{score.name}** is {stage_label(score.achieved)}. "
                f"Optimal would mean: {spec.criteria['optimal']}"
            )
        lines.append("")
    lines.extend(["## Function detail", ""])
    for score in report.scores:
        lines.extend(_function_markdown(score))
    lines.extend(_mapping_markdown())
    lines.extend(_sources_markdown())
    lines.extend(["---", "", fictional_banner(meta.fictional), "", REFERENCE_BANNER, ""])
    return "\n".join(lines)


def render_html(report: Report) -> str:
    meta = report.questionnaire.metadata
    title = f"Identity pillar self-assessment: {meta.organization_name}"
    body = [
        "<header>",
        (
            "<p class='eyebrow'>CISA ZTMM v2.0 · Identity pillar · ztid "
            f"{html.escape(__version__)}</p>"
        ),
        f"<h1>{html.escape(title)}</h1>",
        f"<p class='banner fictional'>{html.escape(fictional_banner(meta.fictional))}</p>",
        f"<p class='banner reference'>{html.escape(REFERENCE_BANNER)}</p>",
        "<dl class='meta'>",
        f"<div><dt>Assessment date</dt><dd>{html.escape(meta.assessment_date)}</dd></div>",
    ]
    if meta.organizational_unit:
        body.append(
            f"<div><dt>Unit</dt><dd>{html.escape(meta.organizational_unit)}</dd></div>"
        )
    if meta.assessor_role:
        body.append(
            f"<div><dt>Assessor role</dt><dd>{html.escape(meta.assessor_role)}</dd></div>"
        )
    body.append(f"<div><dt>Scope</dt><dd>{html.escape(meta.scope)}</dd></div>")
    if meta.narrative:
        body.append(f"<div><dt>Note</dt><dd>{html.escape(meta.narrative)}</dd></div>")
    body.append("</dl></header>")
    body.append("<section>")
    body.append("<h2>How to read the scores</h2>")
    body.append(f"<p>{html.escape(METHODOLOGY)}</p>")
    body.append(_guiding_html())
    body.append("</section>")
    body.append("<section>")
    body.append("<h2>Summary</h2>")
    body.append(
        "<p>Constraining stage (lowest function): "
        f"<strong class='stage {html.escape(report.floor)}'>"
        f"{html.escape(stage_label(report.floor))}</strong></p>"
    )
    body.append(f"<p>{html.escape(_distribution(report))}</p>")
    body.append("<table><caption>Function scores</caption><thead><tr>")
    for heading in ("Function", "Kind", "Achieved", "Target", "Toward the next stage"):
        body.append(f"<th>{heading}</th>")
    body.append("</tr></thead><tbody>")
    for score in report.scores:
        yes, partial, total = progress(score)
        toward = "Optimal reached" if total == 0 else f"{yes} of {total} yes, {partial} partial"
        body.append("<tr>")
        body.append(f"<td>{html.escape(score.name)}</td>")
        body.append(f"<td>{html.escape(KIND_LABELS[score.kind])}</td>")
        body.append(f"<td>{_badge(score.achieved)}</td>")
        body.append(f"<td>{_badge(score.target)}</td>")
        body.append(f"<td>{html.escape(toward)}</td>")
        body.append("</tr>")
    body.append("</tbody></table></section>")
    body.append("<section><h2>OMB M-22-09 identity crosswalk</h2>")
    body.append(
        "<p>Statuses apply the rules in the toolkit data to this questionnaire. "
        "They are not an OMB determination.</p>"
    )
    body.append("<table><caption>M-22-09 identity actions</caption><thead><tr>")
    body.append("<th>Action</th><th>Status</th><th>What the answers show</th>")
    body.append("</tr></thead><tbody>")
    for item in report.crosswalk_results:
        body.append("<tr>")
        body.append(f"<td>{html.escape(item.title)}</td>")
        body.append(f"<td>{_status_badge(item.status)}</td>")
        body.append(f"<td>{html.escape(item.detail)}</td>")
        body.append("</tr>")
    body.append("</tbody></table>")
    for item in report.crosswalk_results:
        body.append(f"<h3>{html.escape(item.title)}</h3>")
        body.append(f"<p>{html.escape(item.statement)}</p>")
        body.append(f"<p class='cite'>{html.escape(item.citation)}</p>")
        body.append(f"<p>{html.escape(item.note)}</p>")
    body.append("</section>")
    body.append("<section><h2>Gaps to the next stage</h2>")
    any_gap = False
    for score in report.scores:
        blocking = score.blocking_next()
        if not blocking or score.gap_to_target == 0:
            continue
        any_gap = True
        destination = blocking[0].stage
        body.append(
            f"<h3>{html.escape(score.name)}: {html.escape(stage_label(score.achieved))} "
            f"to {html.escape(stage_label(destination))}</h3><ul>"
        )
        for item in blocking:
            body.append(
                f"<li><code>{html.escape(item.id)}</code> ({html.escape(item.answer)}): "
                f"{html.escape(item.prompt)}</li>"
            )
        body.append("</ul>")
    if not any_gap:
        body.append("<p>No function is short of its stated target.</p>")
    body.append("</section>")
    body.append("<section><h2>Roadmap</h2>")
    body.append(
        "<p>Work is sequenced one stage at a time. Open M-22-09 actions are in the "
        "crosswalk above. A roadmap item names an action only when that action's rule "
        "is tied to the function.</p>"
    )
    if not report.roadmap:
        body.append("<p>No staged work remains against the stated targets.</p>")
    current = None
    for item in report.roadmap:
        if item.horizon != current:
            current = item.horizon
            body.append(f"<h3>{item.horizon_rank}. {html.escape(item.horizon)}</h3>")
        body.append("<article class='road'>")
        body.append(f"<h4>{html.escape(item.function_name)}</h4>")
        body.append(
            f"<p>{_badge(item.from_stage)} to {_badge(item.to_stage)}</p>"
        )
        body.append(f"<p>{html.escape(item.rationale)}</p>")
        if item.unmet:
            body.append("<p>Still open for the next stage:</p><ul>")
            for line in item.unmet:
                body.append(f"<li>{html.escape(line)}</li>")
            body.append("</ul>")
        if item.open_actions:
            body.append(
                "<p>Open M-22-09 actions tied to this function: "
                + html.escape(", ".join(item.open_actions))
                + ".</p>"
            )
        if item.dependencies:
            body.append("<p>Sequencing notes:</p><ul>")
            for note in item.dependencies:
                body.append(f"<li>{html.escape(note)}</li>")
            body.append("</ul>")
        if item.controls or item.tenets:
            parts = []
            if item.controls:
                parts.append("Related controls: " + ", ".join(item.controls))
            if item.tenets:
                parts.append("Tenets: " + ", ".join(str(number) for number in item.tenets))
            body.append(f"<p class='cite'>{html.escape('. '.join(parts))}.</p>")
        body.append("</article>")
    if report.beyond:
        body.append("<h3>Beyond the stated target</h3>")
        body.append(
            "<p>These functions have reached the target in the questionnaire and are "
            "not yet at Optimal. They are not in the work queue.</p><ul>"
        )
        for score in report.beyond:
            spec = load_pillar().function(score.function_id)
            body.append(
                f"<li><strong>{html.escape(score.name)}</strong> is "
                f"{html.escape(stage_label(score.achieved))}. Optimal would mean: "
                f"{html.escape(spec.criteria['optimal'])}</li>"
            )
        body.append("</ul>")
    body.append("</section>")
    body.append("<section><h2>Function detail</h2>")
    for score in report.scores:
        body.append(_function_html(score))
    body.append("</section>")
    body.append(_mapping_html())
    body.append(_sources_html())
    body.append("<footer>")
    body.append(f"<p>{html.escape(fictional_banner(meta.fictional))}</p>")
    body.append(f"<p>{html.escape(REFERENCE_BANNER)}</p>")
    body.append("</footer>")
    return (
        "<!DOCTYPE html>\n<html lang='en'>\n<head>\n"
        "<meta charset='utf-8'>\n"
        "<meta name='viewport' content='width=device-width, initial-scale=1'>\n"
        f"<title>{html.escape(title)}</title>\n"
        f"<style>\n{_stylesheet()}\n</style>\n</head>\n<body>\n"
        + "\n".join(body)
        + "\n</body>\n</html>\n"
    )


def _distribution(report: Report) -> str:
    parts = [
        f"{report.counts[stage]} at {stage_label(stage)}"
        for stage in ("below_traditional", *STAGES)
        if report.counts[stage]
    ]
    return "Functions: " + "; ".join(parts) + "."


def _guiding_markdown() -> list[str]:
    pillar = load_pillar()
    lines = ["### Stage meanings used as background", ""]
    lines.append(pillar.guiding_criteria_citation)
    lines.append("")
    for stage, text in pillar.guiding_criteria:
        lines.append(f"- **{stage_label(stage)}.** {text}")
    lines.append("")
    lines.append(f"Identity, as CISA uses the word: {pillar.definition}")
    lines.append("")
    lines.append(pillar.definition_citation)
    lines.append("")
    return lines


def _guiding_html() -> str:
    pillar = load_pillar()
    items = "".join(
        f"<li><strong>{html.escape(stage_label(stage))}.</strong> {html.escape(text)}</li>"
        for stage, text in pillar.guiding_criteria
    )
    return (
        "<h3>Stage meanings used as background</h3>"
        f"<p>{html.escape(pillar.guiding_criteria_citation)}</p><ul>{items}</ul>"
        f"<p>{html.escape(pillar.definition)}</p>"
        f"<p class='cite'>{html.escape(pillar.definition_citation)}</p>"
    )


def _roadmap_markdown(item: RoadmapItem) -> list[str]:
    lines = [
        f"#### {item.function_name}",
        "",
        f"{stage_label(item.from_stage)} → {stage_label(item.to_stage)}",
        "",
        item.rationale,
        "",
        "Still open for the next stage:",
        "",
    ]
    lines.extend(f"- {line}" for line in item.unmet)
    lines.append("")
    if item.open_actions:
        lines.append(
            "Open M-22-09 actions tied to this function: " + ", ".join(item.open_actions) + "."
        )
        lines.append("")
    if item.dependencies:
        lines.append("Sequencing notes:")
        lines.append("")
        lines.extend(f"- {note}" for note in item.dependencies)
        lines.append("")
    cites = []
    if item.controls:
        cites.append("Related controls: " + ", ".join(item.controls))
    if item.tenets:
        cites.append("Tenets: " + ", ".join(str(number) for number in item.tenets))
    if cites:
        lines.append(". ".join(cites) + ".")
        lines.append("")
    return lines


def _function_markdown(score: FunctionScore) -> list[str]:
    spec = load_pillar().function(score.function_id)
    lines = [
        f"### {score.name}",
        "",
        f"{KIND_LABELS[score.kind]}. {score.summary}",
        "",
        f"Achieved: **{stage_label(score.achieved)}**. Target: **{stage_label(score.target)}**.",
        "",
    ]
    if score.achieved == "below_traditional":
        lines.append("No Table 2 stage is fully met. The Traditional statement is:")
        lines.append("")
        lines.append(f"> {spec.criteria['traditional']}")
    else:
        lines.append("Published statement for the achieved stage:")
        lines.append("")
        lines.append(f"> {spec.criteria[score.achieved]}")
    lines.append("")
    if score.reading_note:
        lines.extend(["Reading note: " + score.reading_note, ""])
    if score.evidence:
        lines.extend(["Evidence recorded in the questionnaire:", "", score.evidence, ""])
    lines.extend(["| Stage | Indicator | Answer |", "| --- | --- | --- |"])
    for item in score.indicators:
        lines.append(f"| {stage_label(item.stage)} | {_cell(item.prompt)} | {item.answer} |")
    lines.append("")
    linked = controls_for(score.function_id)
    if linked:
        lines.extend(["Related controls:", ""])
        for control in linked:
            rationale = _rationale_for(control.links, score.function_id)
            extra = f" {control.added_in}" if control.added_in else ""
            lines.append(f"- **{control.id}** {control.title}.{extra} {rationale}")
        lines.append("")
    tenets = tenets_for(score.function_id)
    if tenets:
        lines.append("Related SP 800-207 tenets:")
        lines.append("")
        for tenet in tenets:
            rationale = _rationale_for(tenet.links, score.function_id)
            lines.append(f"- Tenet {tenet.number} ({tenet.name}): {tenet.statement} {rationale}")
        lines.append("")
    return lines


def _function_html(score: FunctionScore) -> str:
    spec = load_pillar().function(score.function_id)
    parts = [
        "<article>",
        f"<h3>{html.escape(score.name)}</h3>",
        f"<p>{html.escape(KIND_LABELS[score.kind])}. {html.escape(score.summary)}</p>",
        "<p>Achieved "
        f"{_badge(score.achieved)}. Target {_badge(score.target)}.</p>",
    ]
    if score.achieved == "below_traditional":
        parts.append("<p>No Table 2 stage is fully met. The Traditional statement is:</p>")
        parts.append(f"<blockquote>{html.escape(spec.criteria['traditional'])}</blockquote>")
    else:
        parts.append("<p>Published statement for the achieved stage:</p>")
        parts.append(f"<blockquote>{html.escape(spec.criteria[score.achieved])}</blockquote>")
    if score.reading_note:
        parts.append(f"<p class='note'>{html.escape(score.reading_note)}</p>")
    if score.evidence:
        parts.append("<p><strong>Evidence recorded in the questionnaire.</strong></p>")
        parts.append(f"<p>{html.escape(score.evidence)}</p>")
    parts.append(
        "<table><caption>Indicators</caption><thead><tr>"
        "<th>Stage</th><th>Indicator</th><th>Answer</th></tr></thead><tbody>"
    )
    for item in score.indicators:
        parts.append(
            "<tr>"
            f"<td>{html.escape(stage_label(item.stage))}</td>"
            f"<td>{html.escape(item.prompt)}</td>"
            f"<td>{html.escape(item.answer)}</td>"
            "</tr>"
        )
    parts.append("</tbody></table>")
    linked = controls_for(score.function_id)
    if linked:
        parts.append("<h4>Related controls</h4><ul>")
        for control in linked:
            rationale = _rationale_for(control.links, score.function_id)
            extra = f" {control.added_in}" if control.added_in else ""
            parts.append(
                f"<li><strong>{html.escape(control.id)}</strong> {html.escape(control.title)}."
                f"{html.escape(extra)} {html.escape(rationale)}</li>"
            )
        parts.append("</ul>")
    tenets = tenets_for(score.function_id)
    if tenets:
        parts.append("<h4>Related SP 800-207 tenets</h4><ul>")
        for tenet in tenets:
            rationale = _rationale_for(tenet.links, score.function_id)
            parts.append(
                f"<li>Tenet {tenet.number} ({html.escape(tenet.name)}): "
                f"{html.escape(tenet.statement)} {html.escape(rationale)}</li>"
            )
        parts.append("</ul>")
    parts.append("</article>")
    return "\n".join(parts)


def _mapping_markdown() -> list[str]:
    mappings = load_mappings()
    lines = ["## Control crosswalk", ""]
    lines.append(mappings.catalog.identifier_note)
    lines.append("")
    lines.append(mappings.catalog.release_note)
    lines.append("")
    lines.append(mappings.catalog.title_note)
    lines.append("")
    lines.extend(
        [
            "| Control | Title | Function | Why it is listed |",
            "| --- | --- | --- | --- |",
        ]
    )
    names = {item.id: item.name for item in load_pillar().functions}
    for control in mappings.controls:
        for link in control.links:
            lines.append(
                "| "
                + " | ".join(
                    [
                        control.id,
                        _cell(control.title),
                        _cell(names[link.function]),
                        _cell(link.rationale),
                    ]
                )
                + " |"
            )
    lines.extend(["", "## SP 800-207 tenets", ""])
    for tenet in mappings.tenets:
        linked = ", ".join(names[link.function] for link in tenet.links)
        lines.extend(
            [
                f"### Tenet {tenet.number}. {tenet.name}",
                "",
                tenet.statement,
                "",
                f"Citation: {tenet.citation}",
                "",
                f"Functions: {linked}.",
                "",
            ]
        )
    return lines


def _mapping_html() -> str:
    mappings = load_mappings()
    names = {item.id: item.name for item in load_pillar().functions}
    rows = []
    for control in mappings.controls:
        for link in control.links:
            rows.append(
                "<tr>"
                f"<td><code>{html.escape(control.id)}</code></td>"
                f"<td>{html.escape(control.title)}</td>"
                f"<td>{html.escape(names[link.function])}</td>"
                f"<td>{html.escape(link.rationale)}</td>"
                "</tr>"
            )
    tenets = []
    for tenet in mappings.tenets:
        linked = ", ".join(names[link.function] for link in tenet.links)
        tenets.append(
            f"<h3>Tenet {tenet.number}. {html.escape(tenet.name)}</h3>"
            f"<p>{html.escape(tenet.statement)}</p>"
            f"<p class='cite'>{html.escape(tenet.citation)}</p>"
            f"<p>Functions: {html.escape(linked)}.</p>"
        )
    return (
        "<section><h2>Control crosswalk</h2>"
        f"<p>{html.escape(mappings.catalog.identifier_note)}</p>"
        f"<p>{html.escape(mappings.catalog.release_note)}</p>"
        f"<p>{html.escape(mappings.catalog.title_note)}</p>"
        "<table><caption>NIST SP 800-53 Rev. 5 controls related to Identity functions"
        "</caption>"
        "<thead><tr><th>Control</th><th>Title</th><th>Function</th>"
        "<th>Why it is listed</th></tr></thead>"
        f"<tbody>{''.join(rows)}</tbody></table></section>"
        "<section><h2>SP 800-207 tenets</h2>"
        + "".join(tenets)
        + "</section>"
    )


def _sources_markdown() -> list[str]:
    pillar = load_pillar()
    mappings = load_mappings()
    catalog = mappings.catalog
    return [
        "## Sources",
        "",
        f"- {pillar.document_citation}",
        "- OMB Memorandum M-22-09, January 26, 2022. "
        "https://www.whitehouse.gov/wp-content/uploads/2022/01/m-22-09.pdf",
        f"- {catalog.publication}, {catalog.publication_title}. {catalog.doi}",
        f"- CSRC publication page: {catalog.csrc}",
        f"- OSCAL catalog release {catalog.oscal_release}: {catalog.oscal}",
        "- NIST SP 800-207, Zero Trust Architecture, August 2020. "
        "https://doi.org/10.6028/NIST.SP.800-207",
        "- NIST SP 800-63B is cited by M-22-09 for password practice. "
        "This toolkit does not score assurance levels from that publication.",
        "- NIST SP 800-162 is cited by M-22-09 for attribute-based access control. "
        "This toolkit does not reproduce that publication.",
        "",
    ]


def _sources_html() -> str:
    items = []
    for line in _sources_markdown():
        if line.startswith("- "):
            items.append(f"<li>{html.escape(line[2:])}</li>")
    return f"<section><h2>Sources</h2><ul>{''.join(items)}</ul></section>"


def _rationale_for(links, function_id: str) -> str:
    return next(link.rationale for link in links if link.function == function_id)


def _badge(stage: str) -> str:
    return (
        f"<span class='stage {html.escape(stage)}'>{html.escape(stage_label(stage))}</span>"
    )


def _status_badge(status: str) -> str:
    return f"<span class='status {html.escape(status)}'>{html.escape(status_label(status))}</span>"


def _cell(text: str) -> str:
    return " ".join(text.split()).replace("|", "\\|")


def _stylesheet() -> str:
    path = Path(__file__).resolve().parent / "data" / "report.css"
    return path.read_text(encoding="utf-8")
