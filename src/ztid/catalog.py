"""Load the bundled Identity pillar criteria and crosswalks."""

from __future__ import annotations

import re
from functools import cache
from pathlib import Path

import yaml

from ztid.model import (
    STAGES,
    CatalogMeta,
    Control,
    ControlLink,
    FunctionDef,
    Indicator,
    M22Action,
    M22Rule,
    Mappings,
    PillarInfo,
    SequencingNote,
    SupplementalDef,
    Tenet,
    TenetLink,
)

DATA_DIR = Path(__file__).resolve().parent / "data"
_CONTROL_ID = re.compile(r"^(AC|AU|IA)-\d+(\(\d+\))?$")


class CatalogError(RuntimeError):
    """Bundled reference data is inconsistent."""


def _load_yaml(path: Path) -> dict:
    with path.open(encoding="utf-8") as handle:
        loaded = yaml.safe_load(handle)
    if not isinstance(loaded, dict):
        raise CatalogError(f"{path.name} must be a mapping")
    return loaded


def _text(value: object, where: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise CatalogError(f"{where} must be non-empty text")
    return value.strip()


@cache
def load_pillar() -> PillarInfo:
    raw = _load_yaml(DATA_DIR / "identity_pillar.yaml")
    pillar = raw.get("pillar")
    if not isinstance(pillar, dict):
        raise CatalogError("pillar block is missing")
    guiding = []
    for item in pillar.get("guiding_criteria") or []:
        stage = _text(item.get("stage"), "guiding stage")
        paraphrase = _text(item.get("paraphrase"), "paraphrase")
        guiding.append((stage, paraphrase))
    functions: list[FunctionDef] = []
    seen_ids: set[str] = set()
    indicator_ids: set[str] = set()
    for block in raw.get("functions") or []:
        function_id = _text(block.get("id"), "function id")
        if function_id in seen_ids:
            raise CatalogError(f"duplicate function {function_id}")
        seen_ids.add(function_id)
        criteria = block.get("criteria") or {}
        if set(criteria) != set(STAGES):
            raise CatalogError(f"{function_id} must define all four stages")
        indicators: list[Indicator] = []
        for entry in block.get("indicators") or []:
            indicator = Indicator(
                id=_text(entry.get("id"), f"{function_id} indicator"),
                stage=_text(entry.get("stage"), f"{function_id} indicator stage"),
                prompt=_text(entry.get("prompt"), f"{function_id} prompt"),
            )
            if indicator.stage not in STAGES:
                raise CatalogError(f"{indicator.id} has unknown stage {indicator.stage}")
            if indicator.id in indicator_ids:
                raise CatalogError(f"duplicate indicator {indicator.id}")
            indicator_ids.add(indicator.id)
            indicators.append(indicator)
        for stage in STAGES:
            if not any(item.stage == stage for item in indicators):
                raise CatalogError(f"{function_id} has no {stage} indicators")
        kind = _text(block.get("kind"), f"{function_id} kind")
        if kind not in {"pillar", "cross_cutting"}:
            raise CatalogError(f"{function_id} kind must be pillar or cross_cutting")
        functions.append(
            FunctionDef(
                id=function_id,
                name=_text(block.get("name"), function_id),
                kind=kind,
                summary=_text(block.get("summary"), function_id),
                reading_note=str(block.get("reading_note") or "").strip(),
                criteria={
                    stage: _text(criteria[stage], f"{function_id} {stage}") for stage in STAGES
                },
                indicators=tuple(indicators),
            )
        )
    supplemental: list[SupplementalDef] = []
    supplemental_ids: set[str] = set()
    for entry in raw.get("supplemental") or []:
        item = SupplementalDef(
            id=_text(entry.get("id"), "supplemental id"),
            prompt=_text(entry.get("prompt"), "supplemental prompt"),
            allow_not_applicable=bool(entry.get("allow_not_applicable")),
        )
        if item.id in supplemental_ids:
            raise CatalogError(f"duplicate supplemental {item.id}")
        supplemental_ids.add(item.id)
        supplemental.append(item)
    notes: list[SequencingNote] = []
    known = {item.id for item in functions}
    for entry in raw.get("sequencing_notes") or []:
        note = SequencingNote(
            function=_text(entry.get("function"), "sequencing function"),
            requires_function=_text(entry.get("requires_function"), "sequencing requires"),
            requires_stage=_text(entry.get("requires_stage"), "sequencing stage"),
            note=_text(entry.get("note"), "sequencing note"),
        )
        if note.function not in known or note.requires_function not in known:
            raise CatalogError("sequencing note names an unknown function")
        if note.requires_stage not in STAGES:
            raise CatalogError("sequencing note has an unknown stage")
        notes.append(note)
    return PillarInfo(
        definition=_text(pillar.get("definition"), "definition"),
        definition_citation=_text(pillar.get("definition_citation"), "definition citation"),
        document_citation=_text(pillar.get("document_citation"), "document citation"),
        guiding_criteria=tuple(guiding),
        guiding_criteria_citation=_text(
            pillar.get("guiding_criteria_citation"), "guiding citation"
        ),
        functions=tuple(functions),
        supplemental=tuple(supplemental),
        sequencing_notes=tuple(notes),
    )


def _links(raw_links: object, where: str, known: set[str]) -> tuple[ControlLink, ...]:
    if not isinstance(raw_links, list) or not raw_links:
        raise CatalogError(f"{where} needs at least one link")
    links: list[ControlLink] = []
    for entry in raw_links:
        function = _text(entry.get("function"), where)
        if function not in known:
            raise CatalogError(f"{where} links unknown function {function}")
        stages = tuple(entry.get("stages") or [])
        if not stages or any(stage not in STAGES for stage in stages):
            raise CatalogError(f"{where} has invalid stages")
        links.append(
            ControlLink(
                function=function,
                stages=stages,
                rationale=_text(entry.get("rationale"), where),
            )
        )
    return tuple(links)


@cache
def load_mappings() -> Mappings:
    raw = _load_yaml(DATA_DIR / "mappings.yaml")
    pillar = load_pillar()
    known = set(pillar.function_ids)
    supplemental = {item.id for item in pillar.supplemental}
    meta_raw = raw.get("catalog") or {}
    meta = CatalogMeta(
        publication=_text(meta_raw.get("publication"), "publication"),
        publication_title=_text(meta_raw.get("publication_title"), "publication title"),
        doi=_text(meta_raw.get("doi"), "doi"),
        csrc=_text(meta_raw.get("csrc"), "csrc"),
        oscal=_text(meta_raw.get("oscal"), "oscal"),
        oscal_release=_text(meta_raw.get("oscal_release"), "oscal release"),
        identifier_note=_text(meta_raw.get("identifier_note"), "identifier note"),
        release_note=_text(meta_raw.get("release_note"), "release note"),
        title_note=_text(meta_raw.get("title_note"), "title note"),
    )
    controls: list[Control] = []
    seen: set[str] = set()
    for entry in raw.get("controls") or []:
        control_id = _text(entry.get("id"), "control id")
        if not _CONTROL_ID.match(control_id):
            raise CatalogError(f"control id is not an IA, AC, or AU identifier: {control_id}")
        if control_id in seen:
            raise CatalogError(f"duplicate control {control_id}")
        seen.add(control_id)
        family = control_id.split("-", 1)[0]
        if entry.get("family") != family:
            raise CatalogError(f"{control_id} family does not match its identifier")
        controls.append(
            Control(
                id=control_id,
                title=_text(entry.get("title"), control_id),
                family=family,
                links=_links(entry.get("links"), control_id, known),
                added_in=str(entry.get("added_in") or "").strip(),
            )
        )
    tenets: list[Tenet] = []
    numbers: set[int] = set()
    for entry in raw.get("tenets") or []:
        number = entry.get("number")
        if not isinstance(number, int) or not 1 <= number <= 7:
            raise CatalogError("tenet number must be 1 through 7")
        if number in numbers:
            raise CatalogError(f"duplicate tenet {number}")
        numbers.add(number)
        links = []
        for link in entry.get("links") or []:
            function = _text(link.get("function"), f"tenet {number}")
            if function not in known:
                raise CatalogError(f"tenet {number} links unknown function {function}")
            links.append(
                TenetLink(
                    function=function,
                    rationale=_text(link.get("rationale"), f"tenet {number}"),
                )
            )
        if not links:
            raise CatalogError(f"tenet {number} has no links")
        tenets.append(
            Tenet(
                number=number,
                name=_text(entry.get("name"), f"tenet {number}"),
                statement=_text(entry.get("statement"), f"tenet {number}"),
                citation=_text(entry.get("citation"), f"tenet {number} citation"),
                links=tuple(links),
            )
        )
    if numbers != set(range(1, 8)):
        raise CatalogError("tenets 1 through 7 are all required")
    actions: list[M22Action] = []
    action_ids: set[str] = set()
    for entry in raw.get("m22_actions") or []:
        action_id = _text(entry.get("id"), "m22 id")
        if action_id in action_ids:
            raise CatalogError(f"duplicate M-22-09 action {action_id}")
        action_ids.add(action_id)
        rule_raw = entry.get("rule") or {}
        rule_type = _text(rule_raw.get("type"), action_id)
        rule = M22Rule(
            type=rule_type,
            function=str(rule_raw.get("function") or ""),
            met=str(rule_raw.get("met") or ""),
            partial=str(rule_raw.get("partial") or ""),
            met_stage=str(rule_raw.get("met_stage") or ""),
            partial_stage=str(rule_raw.get("partial_stage") or ""),
            supplemental=str(rule_raw.get("supplemental") or ""),
        )
        _validate_rule(rule, action_id, known, supplemental)
        actions.append(
            M22Action(
                id=action_id,
                title=_text(entry.get("title"), action_id),
                statement=_text(entry.get("statement"), action_id),
                citation=_text(entry.get("citation"), action_id),
                rule=rule,
                note=_text(entry.get("note"), action_id),
            )
        )
    return Mappings(
        catalog=meta,
        controls=tuple(controls),
        tenets=tuple(tenets),
        m22_actions=tuple(actions),
    )


def _validate_rule(rule: M22Rule, action_id: str, known: set[str], supplemental: set[str]) -> None:
    if rule.type == "stage_ladder":
        if rule.function not in known or rule.met not in STAGES or rule.partial not in STAGES:
            raise CatalogError(f"{action_id} stage ladder is incomplete")
    elif rule.type == "supplemental":
        if rule.supplemental not in supplemental:
            raise CatalogError(f"{action_id} supplemental is unknown")
    elif rule.type == "stage_and_signal":
        if (
            rule.function not in known
            or rule.met_stage not in STAGES
            or rule.partial_stage not in STAGES
            or rule.supplemental not in supplemental
        ):
            raise CatalogError(f"{action_id} stage-and-signal rule is incomplete")
    else:
        raise CatalogError(f"{action_id} has unknown rule type {rule.type}")


def controls_for(function_id: str, stage: str | None = None) -> list[Control]:
    """Return controls linked to a function, optionally those tagged for a stage."""
    selected: list[Control] = []
    for control in load_mappings().controls:
        for link in control.links:
            if link.function != function_id:
                continue
            if stage is not None and stage not in link.stages:
                continue
            selected.append(control)
            break
    return selected


def tenets_for(function_id: str) -> list[Tenet]:
    return [
        tenet
        for tenet in load_mappings().tenets
        if any(link.function == function_id for link in tenet.links)
    ]
