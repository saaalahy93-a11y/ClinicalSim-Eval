from dataclasses import dataclass


@dataclass(frozen=True)
class EvaluationResult:
    score: int
    findings: list[str]
