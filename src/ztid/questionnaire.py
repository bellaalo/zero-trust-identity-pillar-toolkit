"""Load and validate a YAML or JSON self-assessment."""

from __future__ import annotations

import json
from datetime import date, datetime
from pathlib import Path

import yaml

from ztid.catalog import load_pillar
from ztid.model import (
    STAGES,
    FunctionResponse,
    Metadata,
    Questionnaire,
)


class QuestionnaireError(Exception):
    def __init__(self, errors: list[str]) -> None:
        self.errors = errors
        super().__init__("\n".join(errors))


def load_questionnaire(path: Path) -> Questionnaire:
    suffix = path.suffix.lower()
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise QuestionnaireError([f"could not read {path}: {exc}"]) from exc
    try:
        if suffix in {".yaml", ".yml"}:
            raw = yaml.safe_load(text)
        elif suffix == ".json":
            raw = json.loads(text)
        else:
            raise QuestionnaireError(["file must be .yaml, .yml, or .json"])
    except yaml.YAMLError as exc:
        raise QuestionnaireError([f"YAML could not be parsed: {exc}"]) from exc
    except json.JSONDecodeError as exc:
        raise QuestionnaireError([f"JSON could not be parsed: {exc}"]) from exc
    return parse_questionnaire(raw)


def parse_questionnaire(raw: object) -> Questionnaire:
    errors: list[str] = []
    if not isinstance(raw, dict):
        raise QuestionnaireError(["the questionnaire must be a mapping"])
    if raw.get("schema_version") != 1:
        errors.append("schema_version must be 1")
    metadata = _metadata(raw.get("metadata"), errors)
    supplemental = _supplemental(raw.get("supplemental"), errors)
    functions = _functions(raw.get("functions"), errors)
    allowed = {"schema_version", "metadata", "supplemental", "functions"}
    unknown = sorted(set(raw) - allowed)
    if unknown:
        errors.append("unknown top-level keys: " + ", ".join(unknown))
    if errors:
        raise QuestionnaireError(errors)
    assert metadata is not None
    return Questionnaire(metadata=metadata, supplemental=supplemental, functions=functions)


def _metadata(raw: object, errors: list[str]) -> Metadata | None:
    if not isinstance(raw, dict):
        errors.append("metadata must be a mapping")
        return None
    name = _required_text(raw, "organization_name", errors)
    unit = _optional_text(raw, "organizational_unit")
    assessor = _optional_text(raw, "assessor_role")
    scope = _required_text(raw, "scope", errors)
    narrative = _optional_text(raw, "narrative")
    when = raw.get("assessment_date")
    parsed = _date(when)
    if parsed is None:
        errors.append("assessment_date must be an ISO date (YYYY-MM-DD)")
        parsed = ""
    fictional = raw.get("fictional")
    if not isinstance(fictional, bool):
        errors.append("fictional must be true or false")
        fictional = False
    allowed = {
        "organization_name",
        "organizational_unit",
        "assessment_date",
        "assessor_role",
        "scope",
        "fictional",
        "narrative",
    }
    unknown = sorted(set(raw) - allowed)
    if unknown:
        errors.append("unknown metadata keys: " + ", ".join(unknown))
    if not name or not scope or not parsed:
        return None
    return Metadata(
        organization_name=name,
        organizational_unit=unit,
        assessment_date=parsed,
        assessor_role=assessor,
        scope=scope,
        fictional=fictional,
        narrative=narrative,
    )


def _supplemental(raw: object, errors: list[str]) -> dict[str, str]:
    pillar = load_pillar()
    if not isinstance(raw, dict):
        errors.append("supplemental must be a mapping of question id to answer")
        return {}
    expected = {item.id: item for item in pillar.supplemental}
    answers: dict[str, str] = {}
    for key in sorted(set(expected) - set(raw)):
        errors.append(f"supplemental answer missing: {key}")
    for key in sorted(set(raw) - set(expected)):
        errors.append(f"unknown supplemental question: {key}")
    for key, spec in expected.items():
        if key not in raw:
            continue
        allowed = {"yes", "partial", "no"}
        if spec.allow_not_applicable:
            allowed.add("not_applicable")
        answer = _answer(raw[key], allowed)
        if answer is None:
            choices = ", ".join(sorted(allowed))
            errors.append(f"supplemental {key} must be one of: {choices}")
        else:
            answers[key] = answer
    return answers


def _functions(raw: object, errors: list[str]) -> dict[str, FunctionResponse]:
    pillar = load_pillar()
    if not isinstance(raw, dict):
        errors.append("functions must be a mapping")
        return {}
    expected = {item.id: item for item in pillar.functions}
    parsed: dict[str, FunctionResponse] = {}
    for key in expected:
        if key not in raw:
            errors.append(f"function missing: {key}")
    for key in raw:
        if key not in expected:
            errors.append(f"unknown function: {key}")
    for function_id, spec in expected.items():
        block = raw.get(function_id)
        if not isinstance(block, dict):
            if function_id in raw:
                errors.append(f"{function_id} must be a mapping")
            continue
        target = block.get("target_stage")
        if target not in STAGES:
            errors.append(f"{function_id}.target_stage must be one of: {', '.join(STAGES)}")
            target = "advanced"
        evidence = block.get("evidence", "")
        if evidence is None:
            evidence = ""
        if not isinstance(evidence, str):
            errors.append(f"{function_id}.evidence must be text")
            evidence = ""
        responses_raw = block.get("responses")
        responses: dict[str, str] = {}
        if not isinstance(responses_raw, dict):
            errors.append(f"{function_id}.responses must be a mapping")
        else:
            known = {item.id for item in spec.indicators}
            for indicator_id in sorted(known - set(responses_raw)):
                errors.append(f"{function_id} is missing indicator {indicator_id}")
            for indicator_id in sorted(set(responses_raw) - known):
                errors.append(f"{function_id} has unknown indicator {indicator_id}")
            for indicator in spec.indicators:
                if indicator.id not in responses_raw:
                    continue
                answer = _answer(responses_raw[indicator.id], {"yes", "partial", "no"})
                if answer is None:
                    errors.append(f"{indicator.id} must be yes, partial, or no")
                else:
                    responses[indicator.id] = answer
        unknown = sorted(set(block) - {"target_stage", "evidence", "responses"})
        if unknown:
            errors.append(f"{function_id} has unknown keys: " + ", ".join(unknown))
        parsed[function_id] = FunctionResponse(
            function_id=function_id,
            target_stage=str(target),
            evidence=evidence.strip(),
            responses=responses,
        )
    return parsed


def _answer(value: object, allowed: set[str]) -> str | None:
    if isinstance(value, bool):
        value = "yes" if value else "no"
    if not isinstance(value, str):
        return None
    normalized = value.strip().lower().replace("-", "_").replace(" ", "_")
    aliases = {"na": "not_applicable", "n_a": "not_applicable"}
    normalized = aliases.get(normalized, normalized)
    if normalized not in allowed:
        return None
    return normalized


def _required_text(raw: dict, key: str, errors: list[str]) -> str:
    value = raw.get(key)
    if isinstance(value, str) and value.strip():
        return value.strip()
    errors.append(f"metadata.{key} is required")
    return ""


def _optional_text(raw: dict, key: str) -> str:
    value = raw.get(key, "")
    if value is None:
        return ""
    if isinstance(value, str):
        return value.strip()
    return str(value).strip()


def _date(value: object) -> str | None:
    if isinstance(value, datetime):
        return value.date().isoformat()
    if isinstance(value, date):
        return value.isoformat()
    if isinstance(value, str):
        try:
            return date.fromisoformat(value).isoformat()
        except ValueError:
            return None
    return None
