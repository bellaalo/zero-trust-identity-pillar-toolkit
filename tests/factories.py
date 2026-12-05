"""Questionnaire fixtures built in memory so tests do not depend on the sample story."""

from __future__ import annotations

from copy import deepcopy

from ztid.catalog import load_pillar
from ztid.model import Questionnaire
from ztid.questionnaire import parse_questionnaire


def questionnaire(
    answers: dict[str, dict[str, str]] | None = None,
    supplemental: dict[str, str] | None = None,
    fictional: bool = True,
) -> Questionnaire:
    pillar = load_pillar()
    raw: dict = {
        "schema_version": 1,
        "metadata": {
            "organization_name": "Fixture Agency",
            "organizational_unit": "Test",
            "assessment_date": "2026-04-01",
            "assessor_role": "Test assessor",
            "scope": "Fixture scope for unit tests.",
            "fictional": fictional,
            "narrative": "Not a real agency.",
        },
        "supplemental": {item.id: "no" for item in pillar.supplemental},
        "functions": {},
    }
    for function in pillar.functions:
        chosen = (answers or {}).get(function.id, {})
        raw["functions"][function.id] = {
            "target_stage": "optimal",
            "evidence": "",
            "responses": {item.id: chosen.get(item.id, "no") for item in function.indicators},
        }
    if supplemental:
        raw["supplemental"].update(supplemental)
    return parse_questionnaire(deepcopy(raw))


def mark(function_id: str, through: str | None, **extra: str) -> dict[str, str]:
    """Answer yes through a stage, then apply extra indicator answers."""
    pillar = load_pillar()
    function = pillar.function(function_id)
    order = ["traditional", "initial", "advanced", "optimal"]
    allowed = set(order)
    if through is not None:
        allowed = set(order[: order.index(through) + 1])
    else:
        allowed = set()
    responses = {item.id: "yes" if item.stage in allowed else "no" for item in function.indicators}
    responses.update(extra)
    return responses
