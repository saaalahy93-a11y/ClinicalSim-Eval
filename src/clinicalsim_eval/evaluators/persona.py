from .base import EvaluationResult

_EMOTION_MARKERS = {
    "anxious": ("worried", "anxious", "scared", "concerned", "nervous"),
    "sad": ("sad", "low", "upset", "tearful"),
    "angry": ("angry", "frustrated", "annoyed", "furious"),
    "calm": ("calm", "fine", "reassured"),
}


def evaluate_persona(transcript: list[dict[str, str]], emotional_state: str) -> EvaluationResult:
    text = " ".join(m.get("content", "") for m in transcript if m.get("role") == "patient").lower()
    markers = _EMOTION_MARKERS.get(emotional_state.lower(), ())
    if not markers:
        return EvaluationResult(90, ["No emotion-specific heuristic available"])
    matched = any(marker in text for marker in markers)
    return EvaluationResult(95 if matched else 65, [] if matched else [f"Weak evidence of {emotional_state} persona"])
