"""Score Identity-pillar functions from questionnaire answers."""

from __future__ import annotations

from ztid.catalog import load_pillar
from ztid.model import (
    STAGES,
    FunctionScore,
    IndicatorResult,
    Questionnaire,
    next_stage,
)


def score_questionnaire(questionnaire: Questionnaire) -> list[FunctionScore]:
    pillar = load_pillar()
    scores: list[FunctionScore] = []
    for spec in pillar.functions:
        response = questionnaire.functions[spec.id]
        indicators = [
            IndicatorResult(
                id=item.id,
                stage=item.stage,
                prompt=item.prompt,
                answer=response.responses[item.id],
            )
            for item in spec.indicators
        ]
        achieved = _achieved(indicators)
        scores.append(
            FunctionScore(
                function_id=spec.id,
                name=spec.name,
                kind=spec.kind,
                summary=spec.summary,
                reading_note=spec.reading_note,
                achieved=achieved,
                target=response.target_stage,
                evidence=response.evidence,
                indicators=indicators,
            )
        )
    return scores


def _achieved(indicators: list[IndicatorResult]) -> str:
    """Highest stage whose indicators, and every lower stage's, are all yes."""
    achieved = "below_traditional"
    for stage in STAGES:
        stage_items = [item for item in indicators if item.stage == stage]
        if stage_items and all(item.answer == "yes" for item in stage_items):
            achieved = stage
            continue
        break
    return achieved


def floor_stage(scores: list[FunctionScore]) -> str:
    return min(scores, key=lambda item: item.achieved_index).achieved


def stage_counts(scores: list[FunctionScore]) -> dict[str, int]:
    counts = {stage: 0 for stage in ("below_traditional", *STAGES)}
    for score in scores:
        counts[score.achieved] += 1
    return counts


def progress(score: FunctionScore) -> tuple[int, int, int]:
    """Return (yes count, partial count, total) for the next stage, or zeros at Optimal."""
    nxt = next_stage(score.achieved)
    if nxt is None:
        return (0, 0, 0)
    items = score.at_stage(nxt)
    yes = sum(1 for item in items if item.answer == "yes")
    partial = sum(1 for item in items if item.answer == "partial")
    return (yes, partial, len(items))
