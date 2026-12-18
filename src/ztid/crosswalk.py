"""Crosswalk scored functions to OMB M-22-09 identity actions."""

from __future__ import annotations

from ztid.catalog import load_mappings
from ztid.model import (
    STATUS_LABELS,
    CrosswalkResult,
    FunctionScore,
    Questionnaire,
    stage_index,
    stage_label,
)


def crosswalk(questionnaire: Questionnaire, scores: list[FunctionScore]) -> list[CrosswalkResult]:
    by_id = {item.function_id: item for item in scores}
    results: list[CrosswalkResult] = []
    for action in load_mappings().m22_actions:
        status, detail = _status(action.rule, questionnaire, by_id)
        extra = _annotation(action.id, by_id)
        if extra:
            detail = f"{detail} {extra}"
        results.append(
            CrosswalkResult(
                action_id=action.id,
                title=action.title,
                statement=action.statement,
                citation=action.citation,
                status=status,
                detail=detail,
                note=action.note,
            )
        )
    return results


def _status(
    rule,
    questionnaire: Questionnaire,
    scores: dict[str, FunctionScore],
) -> tuple[str, str]:
    if rule.type == "supplemental":
        answer = questionnaire.supplemental[rule.supplemental]
        return _from_answer(answer), _supplemental_detail(rule.supplemental, answer)
    if rule.type == "stage_ladder":
        score = scores[rule.function]
        return _ladder(score, rule.met, rule.partial)
    if rule.type == "stage_and_signal":
        score = scores[rule.function]
        answer = questionnaire.supplemental[rule.supplemental]
        return _stage_and_signal(score, rule.met_stage, rule.partial_stage, answer)
    raise RuntimeError(f"unknown rule {rule.type}")


def _ladder(score: FunctionScore, met: str, partial: str) -> tuple[str, str]:
    if score.achieved_index >= stage_index(met):
        status = "met"
    elif score.achieved_index >= stage_index(partial):
        status = "partial"
    else:
        status = "not_met"
    detail = (
        f"{score.name} is {stage_label(score.achieved)}. "
        f"This crosswalk treats {stage_label(met)} as met and {stage_label(partial)} as partial."
    )
    return status, detail


def _stage_and_signal(
    score: FunctionScore,
    met_stage: str,
    partial_stage: str,
    answer: str,
) -> tuple[str, str]:
    stage_met = score.achieved_index >= stage_index(met_stage)
    stage_partial = score.achieved_index >= stage_index(partial_stage)
    if stage_met and answer == "yes":
        status = "met"
    elif not stage_partial and answer != "yes":
        status = "not_met"
    elif not stage_partial and answer == "yes":
        status = "not_met"
    elif stage_partial and not stage_met and answer == "no":
        status = "not_met"
    else:
        status = "partial"
    detail = (
        f"{score.name} is {stage_label(score.achieved)}; "
        f"application-layer MFA is {answer.replace('_', ' ')}. "
        f"Met requires {stage_label(met_stage)} authentication and application-layer enforcement."
    )
    return status, detail


def _from_answer(answer: str) -> str:
    if answer == "yes":
        return "met"
    if answer == "partial":
        return "partial"
    if answer == "not_applicable":
        return "not_applicable"
    return "not_met"


def _supplemental_detail(supplemental_id: str, answer: str) -> str:
    from ztid.catalog import load_pillar

    prompt = next(item.prompt for item in load_pillar().supplemental if item.id == supplemental_id)
    shown = answer.replace("_", " ")
    return f"Answer: {shown}. Question: {prompt}"


def _annotation(action_id: str, scores: dict[str, FunctionScore]) -> str:
    if action_id != "centralized-identity":
        return ""
    automation = scores["automation_orchestration"]
    if automation.achieved_index >= stage_index("initial"):
        return ""
    return (
        "Automation and orchestration is "
        f"{stage_label(automation.achieved)}. M-22-09 describes centralized identity "
        "as the practical way for a large agency to disable departing users promptly. "
        "That lifecycle outcome is still open on this questionnaire."
    )


def status_label(status: str) -> str:
    return STATUS_LABELS[status]
