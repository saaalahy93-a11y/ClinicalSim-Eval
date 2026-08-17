from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class ClinicalCase:
    id: str
    title: str
    demographics: dict[str, Any]
    presenting_complaint: str
    history: dict[str, Any]
    emotional_state: str
    red_flags: list[str]
    expected_information: list[str]

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ClinicalCase:
        required = {
            "id", "title", "demographics", "presenting_complaint", "history",
            "emotional_state", "red_flags", "expected_information",
        }
        missing = sorted(required.difference(data))
        if missing:
            raise ValueError(f"Missing required case fields: {', '.join(missing)}")
        return cls(**{key: data[key] for key in required})
