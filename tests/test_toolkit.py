from __future__ import annotations

import json
from pathlib import Path

import pytest
from tests.factories import mark, questionnaire
from tests.verified_titles import VERIFIED_TITLES

from ztid.catalog import load_mappings, load_pillar
from ztid.cli import main
from ztid.crosswalk import crosswalk
from ztid.questionnaire import QuestionnaireError, load_questionnaire, parse_questionnaire
from ztid.render import build_report, render_html, render_markdown
from ztid.roadmap import build_roadmap
from ztid.scoring import floor_stage, score_questionnaire

ROOT = Path(__file__).resolve().parents[1]
SAMPLE = ROOT / "examples" / "riverbend-federal-services.yaml"
SAMPLE_MD = ROOT / "examples" / "output" / "riverbend-federal-services.md"
SAMPLE_HTML = ROOT / "examples" / "output" / "riverbend-federal-services.html"

EXPECTED_SAMPLE = {
    "authentication": "initial",
    "identity_stores": "initial",
    "risk_assessments": "traditional",
    "access_management": "initial",
    "visibility_analytics": "initial",
    "automation_orchestration": "traditional",
    "governance": "advanced",
}


def test_catalog_and_control_titles_match_the_verified_set() -> None:
    load_pillar()
    mappings = load_mappings()
    found = {control.id: control.title for control in mappings.controls}
    assert found == VERIFIED_TITLES
    ia13 = next(control for control in mappings.controls if control.id == "IA-13")
    assert "5.1.1" in ia13.added_in
    assert "5.2.0" in ia13.added_in
    numbers = [tenet.number for tenet in mappings.tenets]
    assert numbers == [1, 2, 3, 4, 5, 6, 7]


def test_all_no_is_below_traditional() -> None:
    scores = score_questionnaire(questionnaire())
    assert {item.achieved for item in scores} == {"below_traditional"}
    assert floor_stage(scores) == "below_traditional"


def test_partial_does_not_complete_a_stage() -> None:
    answers = {
        "authentication": mark(
            "authentication",
            "traditional",
            **{"auth-initial-mfa": "partial", "auth-initial-attributes": "yes"},
        )
    }
    scored = score_questionnaire(questionnaire(answers))
    score = next(item for item in scored if item.function_id == "authentication")
    assert score.achieved == "traditional"
    assert any(item.answer == "partial" for item in score.blocking_next())


def test_higher_stage_does_not_skip_a_gap() -> None:
    responses = mark("identity_stores", "optimal")
    responses["stores-initial-integration"] = "no"
    scores = score_questionnaire(questionnaire({"identity_stores": responses}))
    identity = next(item for item in scores if item.function_id == "identity_stores")
    assert identity.achieved == "traditional"


def test_all_yes_is_optimal() -> None:
    pillar = load_pillar()
    answers = {function.id: mark(function.id, "optimal") for function in pillar.functions}
    scores = score_questionnaire(questionnaire(answers))
    assert {item.achieved for item in scores} == {"optimal"}


def test_sample_scores_and_crosswalk() -> None:
    report = build_report(load_questionnaire(SAMPLE))
    achieved = {item.function_id: item.achieved for item in report.scores}
    assert achieved == EXPECTED_SAMPLE
    assert report.floor == "traditional"
    assert report.questionnaire.metadata.fictional is True
    by_action = {item.action_id: item.status for item in report.crosswalk_results}
    assert by_action["centralized-identity"] == "partial"
    assert by_action["phishing-resistant-workforce"] == "partial"
    assert by_action["application-layer-mfa"] == "partial"
    assert by_action["phishing-resistant-public-option"] == "not_met"
    assert by_action["password-policy"] == "not_met"
    assert by_action["device-signal"] == "partial"
    assert [item.function_id for item in report.roadmap] == [
        "automation_orchestration",
        "risk_assessments",
        "authentication",
        "identity_stores",
        "access_management",
        "visibility_analytics",
        "governance",
    ]
    assert report.roadmap[0].horizon == "Foundation"
    assert report.roadmap[-1].horizon == "Continuous identity"
    access = next(item for item in report.roadmap if item.function_id == "access_management")
    assert any("Authentication" in note for note in access.dependencies)
    authentication = next(item for item in report.roadmap if item.function_id == "authentication")
    assert "IA-2(12)" in authentication.controls
    assert "IA-2(8)" in authentication.controls


def test_phishing_resistant_action_is_met_only_when_both_conditions_hold() -> None:
    pillar = load_pillar()
    answers = {function.id: mark(function.id, "optimal") for function in pillar.functions}
    met = questionnaire(answers, {"application_layer_mfa": "yes"})
    scores = score_questionnaire(met)
    status = {item.action_id: item.status for item in crosswalk(met, scores)}
    assert status["phishing-resistant-workforce"] == "met"
    assert status["centralized-identity"] == "met"

    advanced_only = questionnaire(
        {"authentication": mark("authentication", "advanced")},
        {"application_layer_mfa": "no"},
    )
    advanced_scores = score_questionnaire(advanced_only)
    advanced_crosswalk = crosswalk(advanced_only, advanced_scores)
    advanced_status = {item.action_id: item.status for item in advanced_crosswalk}
    assert advanced_status["phishing-resistant-workforce"] == "partial"


def test_public_option_can_be_not_applicable() -> None:
    loaded = questionnaire(supplemental={"phishing_resistant_public_option": "not_applicable"})
    results = crosswalk(loaded, score_questionnaire(loaded))
    status = {item.action_id: item.status for item in results}
    assert status["phishing-resistant-public-option"] == "not_applicable"


def test_yaml_yes_no_are_not_dropped() -> None:
    text = SAMPLE.read_text(encoding="utf-8")
    assert "auth-initial-mfa: yes" in text
    sample = load_questionnaire(SAMPLE)
    assert sample.functions["authentication"].responses["auth-initial-mfa"] == "yes"
    assert sample.functions["authentication"].responses["auth-advanced-all-identities"] == "no"
    assert sample.metadata.assessment_date == "2026-03-18"


def test_validation_reports_every_problem() -> None:
    with pytest.raises(QuestionnaireError) as caught:
        parse_questionnaire({"schema_version": 2, "metadata": {}, "note": "extra"})
    text = "\n".join(caught.value.errors)
    assert "schema_version" in text
    assert "organization_name" in text
    assert "unknown top-level" in text


def test_json_questionnaire_scores(tmp_path: Path) -> None:
    pillar = load_pillar()
    raw = {
        "schema_version": 1,
        "metadata": {
            "organization_name": "JSON Fixture",
            "assessment_date": "2026-06-01",
            "scope": "JSON loader.",
            "fictional": True,
        },
        "supplemental": {item.id: "no" for item in pillar.supplemental},
        "functions": {
            function.id: {
                "target_stage": "initial",
                "evidence": "<script>alert(1)</script>",
                "responses": {
                    item.id: "yes" if item.stage == "traditional" else "no"
                    for item in function.indicators
                },
            }
            for function in pillar.functions
        },
    }
    path = tmp_path / "fixture.json"
    path.write_text(json.dumps(raw), encoding="utf-8")
    report = build_report(load_questionnaire(path))
    assert floor_stage(report.scores) == "traditional"
    page = render_html(report)
    assert "<script>alert" not in page
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in page
    assert "FICTIONAL SAMPLE" in page
    assert "IA-2" in render_markdown(report)
    assert "Tenet 6" in render_markdown(report)


def test_sample_reports_are_current() -> None:
    report = build_report(load_questionnaire(SAMPLE))
    assert SAMPLE_MD.read_text(encoding="utf-8") == render_markdown(report)
    assert SAMPLE_HTML.read_text(encoding="utf-8") == render_html(report)
    markdown = SAMPLE_MD.read_text(encoding="utf-8")
    for label in ("Traditional", "Initial", "Advanced", "Optimal"):
        assert label in markdown
    assert "FICTIONAL SAMPLE" in markdown
    assert "not an assessment of any real agency" in markdown
    assert "IA-2(12)" in markdown
    assert "IA-13" in markdown
    assert "M-22-09" in markdown
    assert "Below Traditional" not in markdown
    assert "Riverbend Federal Services" in SAMPLE_HTML.read_text(encoding="utf-8")


def test_cli_validate_assess_init_and_mappings(tmp_path: Path) -> None:
    assert main(["validate", str(SAMPLE)]) == 0
    out = tmp_path / "out"
    assert main(["assess", str(SAMPLE), "--format", "both", "--output", str(out)]) == 0
    assert (out / "riverbend-federal-services.md").is_file()
    assert (out / "riverbend-federal-services.html").is_file()
    blank = tmp_path / "blank.yaml"
    assert main(["init", "-o", str(blank)]) == 0
    assert main(["validate", str(blank)]) == 0
    assert main(["init", "-o", str(blank)]) == 2
    assert main(["criteria", "authentication"]) == 0
    assert main(["criteria", "not-a-function"]) == 2
    assert main(["mappings", "--framework", "nist-800-53", "--function", "authentication"]) == 0
    assert main(["mappings", "--framework", "nist-800-207"]) == 0
    assert main(["mappings", "--framework", "omb-m-22-09"]) == 0
    assert main(["validate", str(tmp_path / "missing.yaml")]) == 2


def test_roadmap_builder_accepts_crosswalk_results() -> None:
    loaded = load_questionnaire(SAMPLE)
    scores = score_questionnaire(loaded)
    items = build_roadmap(scores, crosswalk(loaded, scores))
    assert items[0].to_stage == "initial"
    assert "AC-2(1)" in items[0].controls
