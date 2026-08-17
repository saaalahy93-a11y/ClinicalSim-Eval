from .evaluators.base import EvaluationResult


def build_report(case_id: str, results: dict[str, EvaluationResult]) -> dict:
    scores = [result.score for result in results.values()]
    overall = round(sum(scores) / len(scores)) if scores else 0
    return {
        "case_id": case_id,
        "overall_score": overall,
        "evaluations": {
            name: {"score": result.score, "findings": result.findings}
            for name, result in results.items()
        },
    }
