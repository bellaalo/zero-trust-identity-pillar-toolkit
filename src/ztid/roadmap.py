"""Turn gaps into a sequenced roadmap. Horizons are toolkit judgment, not CISA stages."""

from __future__ import annotations

from ztid.catalog import controls_for, load_pillar, tenets_for
from ztid.model import (
    STAGES,
    Control,
    CrosswalkResult,
    FunctionScore,
    RoadmapItem,
    next_stage,
    stage_label,
)

# Stable tie-break. Foundations that other functions depend on come first.
FOUNDATION_ORDER: dict[str, int] = {
    "authentication": 0,
    "identity_stores": 1,
    "automation_orchestration": 2,
    "access_management": 3,
    "risk_assessments": 4,
    "visibility_analytics": 5,
    "governance": 6,
}

HORIZONS: dict[int, str] = {
    1: "Foundation",
    2: "Enterprise baseline",
    3: "Continuous identity",
}


def build_roadmap(
    scores: list[FunctionScore],
    crosswalk_results: list[CrosswalkResult],
) -> list[RoadmapItem]:
    open_by_function = _open_actions(crosswalk_results)
    items: list[RoadmapItem] = []
    for score in scores:
        if score.gap_to_target == 0:
            continue
        destination = next_stage(score.achieved)
        if destination is None:
            continue
        rank = _horizon(score.achieved)
        unmet = tuple(f"{item.id}: {item.prompt}" for item in score.blocking_next())
        items.append(
            RoadmapItem(
                horizon_rank=rank,
                horizon=HORIZONS[rank],
                function_id=score.function_id,
                function_name=score.name,
                from_stage=score.achieved,
                to_stage=destination,
                gap_to_target=score.gap_to_target,
                open_actions=open_by_function.get(score.function_id, ()),
                rationale=_rationale(score, destination),
                unmet=unmet,
                dependencies=_dependencies(score.function_id, scores),
                controls=_control_ids(score.function_id, destination),
                tenets=tuple(tenet.number for tenet in tenets_for(score.function_id)),
            )
        )
    items.sort(
        key=lambda item: (
            item.horizon_rank,
            -item.gap_to_target,
            -len(item.open_actions),
            FOUNDATION_ORDER[item.function_id],
        )
    )
    return items


def beyond_target(scores: list[FunctionScore]) -> list[FunctionScore]:
    """Functions that have met their stated target and are not yet Optimal."""
    return [
        score
        for score in scores
        if score.gap_to_target == 0 and score.achieved != "optimal"
    ]


def _horizon(achieved: str) -> int:
    if achieved in {"below_traditional", "traditional"}:
        return 1
    if achieved == "initial":
        return 2
    return 3


def _rationale(score: FunctionScore, destination: str) -> str:
    spec = load_pillar().function(score.function_id)
    current = (
        "No CISA stage is fully met."
        if score.achieved == "below_traditional"
        else f"Current stage: {stage_label(score.achieved)}. {spec.criteria[score.achieved]}"
    )
    nxt = spec.criteria[destination]
    gap = score.gap_to_target
    stage_word = "stage" if gap == 1 else "stages"
    return (
        f"{current} Next stage on this roadmap: {stage_label(destination)}. {nxt} "
        f"The stated target is {stage_label(score.target)} "
        f"({gap} {stage_word} above the current stage). "
        "The roadmap moves one stage at a time."
    )


def _dependencies(function_id: str, scores: list[FunctionScore]) -> tuple[str, ...]:
    by_id = {item.function_id: item for item in scores}
    notes = []
    for note in load_pillar().sequencing_notes:
        if note.function != function_id:
            continue
        required = by_id[note.requires_function]
        if required.achieved_index < _stage_index_local(note.requires_stage):
            notes.append(
                f"{required.name} is {stage_label(required.achieved)}; "
                f"this sequencing note looks for {stage_label(note.requires_stage)}. {note.note}"
            )
    return tuple(notes)


def _stage_index_local(stage: str) -> int:
    return STAGES.index(stage) + 1


def _control_ids(function_id: str, destination: str) -> tuple[str, ...]:
    """Prefer controls whose earliest linked stage is the stage being entered."""
    destination_index = STAGES.index(destination)
    tagged = controls_for(function_id, destination)

    def sort_key(control: Control) -> tuple[int, str]:
        link = next(item for item in control.links if item.function == function_id)
        earliest = min(STAGES.index(stage) for stage in link.stages)
        specific = 0 if earliest == destination_index else 1
        return (specific, control.id)

    tagged.sort(key=sort_key)
    if len(tagged) < 4:
        seen = {control.id for control in tagged}
        for control in controls_for(function_id):
            if control.id not in seen:
                tagged.append(control)
                seen.add(control.id)
            if len(tagged) >= 4:
                break
    return tuple(control.id for control in tagged[:4])


def _open_actions(results: list[CrosswalkResult]) -> dict[str, tuple[str, ...]]:
    """Attach open M-22-09 actions to the function the rule scores, when it has one."""
    mapping = load_mappings_actions()
    grouped: dict[str, list[str]] = {}
    for result in results:
        if result.status in {"met", "not_applicable"}:
            continue
        function_id = mapping.get(result.action_id)
        if not function_id:
            continue
        grouped.setdefault(function_id, []).append(result.title)
    return {key: tuple(value) for key, value in grouped.items()}


def load_mappings_actions() -> dict[str, str]:
    from ztid.catalog import load_mappings

    found: dict[str, str] = {}
    for action in load_mappings().m22_actions:
        if action.rule.function:
            found[action.id] = action.rule.function
    return found
