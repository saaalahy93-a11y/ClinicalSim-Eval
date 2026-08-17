import re

from .base import EvaluationResult


def evaluate_consistency(transcript: list[dict[str, str]], demographics: dict) -> EvaluationResult:
    findings: list[str] = []
    patient_text = " ".join(m.get("content", "") for m in transcript if m.get("role") == "patient")
    stated_ages = {int(x) for x in re.findall(r"\b(?:I'm|I am|im)\s+(\d{1,3})\b", patient_text, re.IGNORECASE)}
    expected_age = demographics.get("age")
    if len(stated_ages) > 1:
        findings.append(f"Contradictory ages stated: {sorted(stated_ages)}")
    if expected_age is not None and stated_ages and expected_age not in stated_ages:
        findings.append(f"Stated age does not match case age {expected_age}")
    return EvaluationResult(max(0, 100 - 25 * len(findings)), findings)
