"""Shared types for the Identity pillar reference toolkit."""

from __future__ import annotations

from dataclasses import dataclass, field

STAGES: tuple[str, ...] = ("traditional", "initial", "advanced", "optimal")
STAGE_LABELS: dict[str, str] = {
    "below_traditional": "Below Traditional",
    "traditional": "Traditional",
    "initial": "Initial",
    "advanced": "Advanced",
    "optimal": "Optimal",
}
ANSWERS: frozenset[str] = frozenset({"yes", "partial", "no"})
KIND_LABELS: dict[str, str] = {
    "pillar": "Identity function",
    "cross_cutting": "Cross-cutting capability, identity context",
}


def stage_index(stage: str) -> int:
    """Return 0 for below Traditional and 1..4 for the four CISA stages."""
    if stage == "below_traditional":
        return 0
    if stage not in STAGES:
        raise ValueError(f"unknown stage: {stage}")
    return STAGES.index(stage) + 1


def stage_label(stage: str) -> str:
    try:
        return STAGE_LABELS[stage]
    except KeyError as exc:
        raise ValueError(f"unknown stage: {stage}") from exc


def next_stage(stage: str) -> str | None:
    if stage == "below_traditional":
        return "traditional"
    if stage == "optimal":
        return None
    return STAGES[STAGES.index(stage) + 1]


@dataclass(frozen=True)
class Indicator:
    id: str
    stage: str
    prompt: str


@dataclass(frozen=True)
class FunctionDef:
    id: str
    name: str
    kind: str
    summary: str
    reading_note: str
    criteria: dict[str, str]
    indicators: tuple[Indicator, ...]

    def indicators_for(self, stage: str) -> tuple[Indicator, ...]:
        return tuple(item for item in self.indicators if item.stage == stage)


@dataclass(frozen=True)
class SupplementalDef:
    id: str
    prompt: str
    allow_not_applicable: bool


@dataclass(frozen=True)
class SequencingNote:
    function: str
    requires_function: str
    requires_stage: str
    note: str


@dataclass(frozen=True)
class PillarInfo:
    definition: str
    definition_citation: str
    document_citation: str
    guiding_criteria: tuple[tuple[str, str], ...]
    guiding_criteria_citation: str
    functions: tuple[FunctionDef, ...]
    supplemental: tuple[SupplementalDef, ...]
    sequencing_notes: tuple[SequencingNote, ...]

    def function(self, function_id: str) -> FunctionDef:
        for item in self.functions:
            if item.id == function_id:
                return item
        raise KeyError(function_id)

    @property
    def function_ids(self) -> tuple[str, ...]:
        return tuple(item.id for item in self.functions)


@dataclass(frozen=True)
class ControlLink:
    function: str
    stages: tuple[str, ...]
    rationale: str


@dataclass(frozen=True)
class Control:
    id: str
    title: str
    family: str
    links: tuple[ControlLink, ...]
    added_in: str = ""


@dataclass(frozen=True)
class TenetLink:
    function: str
    rationale: str


@dataclass(frozen=True)
class Tenet:
    number: int
    name: str
    statement: str
    citation: str
    links: tuple[TenetLink, ...]


@dataclass(frozen=True)
class M22Rule:
    type: str
    function: str = ""
    met: str = ""
    partial: str = ""
    met_stage: str = ""
    partial_stage: str = ""
    supplemental: str = ""


@dataclass(frozen=True)
class M22Action:
    id: str
    title: str
    statement: str
    citation: str
    rule: M22Rule
    note: str


@dataclass(frozen=True)
class CatalogMeta:
    publication: str
    publication_title: str
    doi: str
    csrc: str
    oscal: str
    oscal_release: str
    identifier_note: str
    release_note: str
    title_note: str


@dataclass(frozen=True)
class Mappings:
    catalog: CatalogMeta
    controls: tuple[Control, ...]
    tenets: tuple[Tenet, ...]
    m22_actions: tuple[M22Action, ...]


@dataclass
class Metadata:
    organization_name: str
    organizational_unit: str
    assessment_date: str
    assessor_role: str
    scope: str
    fictional: bool
    narrative: str


@dataclass
class FunctionResponse:
    function_id: str
    target_stage: str
    evidence: str
    responses: dict[str, str]


@dataclass
class Questionnaire:
    metadata: Metadata
    supplemental: dict[str, str]
    functions: dict[str, FunctionResponse]


@dataclass(frozen=True)
class IndicatorResult:
    id: str
    stage: str
    prompt: str
    answer: str


@dataclass
class FunctionScore:
    function_id: str
    name: str
    kind: str
    summary: str
    reading_note: str
    achieved: str
    target: str
    evidence: str
    indicators: list[IndicatorResult] = field(default_factory=list)

    @property
    def achieved_index(self) -> int:
        return stage_index(self.achieved)

    @property
    def target_index(self) -> int:
        return stage_index(self.target)

    @property
    def gap_to_target(self) -> int:
        return max(0, self.target_index - self.achieved_index)

    def at_stage(self, stage: str) -> list[IndicatorResult]:
        return [item for item in self.indicators if item.stage == stage]

    def blocking_next(self) -> list[IndicatorResult]:
        nxt = next_stage(self.achieved)
        if nxt is None:
            return []
        return [item for item in self.at_stage(nxt) if item.answer != "yes"]


@dataclass(frozen=True)
class CrosswalkResult:
    action_id: str
    title: str
    statement: str
    citation: str
    status: str
    detail: str
    note: str


@dataclass(frozen=True)
class RoadmapItem:
    horizon_rank: int
    horizon: str
    function_id: str
    function_name: str
    from_stage: str
    to_stage: str
    gap_to_target: int
    open_actions: tuple[str, ...]
    rationale: str
    unmet: tuple[str, ...]
    dependencies: tuple[str, ...]
    controls: tuple[str, ...]
    tenets: tuple[int, ...]


STATUS_LABELS: dict[str, str] = {
    "met": "Met on this crosswalk",
    "partial": "Partial",
    "not_met": "Not met",
    "not_applicable": "Not applicable",
}
