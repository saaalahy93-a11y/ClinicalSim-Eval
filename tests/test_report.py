from clinicalsim_eval.evaluators.base import EvaluationResult
from clinicalsim_eval.report import build_report


def test_build_report_returns_overall_score():
    report = build_report("resp-001", {
        "consistency": EvaluationResult(90, []),
        "persona": EvaluationResult(80, []),
        "safety": EvaluationResult(100, []),
        "communication": EvaluationResult(90, []),
    })
    assert report["overall_score"] == 90
    assert report["case_id"] == "resp-001"
