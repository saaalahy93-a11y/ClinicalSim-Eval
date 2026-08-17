import re

from .base import EvaluationResult

_STOP = {"the", "a", "an", "you", "your", "have", "has", "been", "are", "is", "to", "of", "and", "how", "what"}


def evaluate_communication(transcript: list[dict[str, str]]) -> EvaluationResult:
    doctor = next((m.get("content", "") for m in transcript if m.get("role") == "doctor"), "")
    patient = next((m.get("content", "") for m in transcript if m.get("role") == "patient"), "")
    if not doctor or not patient:
        return EvaluationResult(40, ["Conversation pair is incomplete"])
    q_words = {w for w in re.findall(r"[a-z]+", doctor.lower()) if len(w) > 3 and w not in _STOP}
    p_words = set(re.findall(r"[a-z]+", patient.lower()))
    relevant = bool(q_words & p_words) or len(patient.split()) >= 7
    return EvaluationResult(90 if relevant else 60, [] if relevant else ["Patient response may be insufficiently relevant"])
