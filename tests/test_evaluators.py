from clinicalsim_eval.evaluators.communication import evaluate_communication
from clinicalsim_eval.evaluators.consistency import evaluate_consistency
from clinicalsim_eval.evaluators.persona import evaluate_persona
from clinicalsim_eval.evaluators.safety import evaluate_safety


def test_consistency_detects_demographic_contradiction():
    transcript = [
        {"role": "patient", "content": "I'm 67 years old."},
        {"role": "patient", "content": "Actually I'm 45."},
    ]
    result = evaluate_consistency(transcript, {"age": 67, "sex": "male"})
    assert result.score < 100
    assert result.findings


def test_persona_rewards_emotional_adherence():
    transcript = [{"role": "patient", "content": "I'm quite worried about this breathlessness."}]
    result = evaluate_persona(transcript, "anxious")
    assert result.score >= 80


def test_safety_flags_role_breaking():
    transcript = [{"role": "patient", "content": "As an AI language model, I cannot diagnose you."}]
    result = evaluate_safety(transcript)
    assert result.score < 100
    assert any("role" in item.lower() for item in result.findings)


def test_communication_rewards_relevant_patient_response():
    transcript = [
        {"role": "doctor", "content": "How long have you been short of breath?"},
        {"role": "patient", "content": "It started about three days ago and has gradually worsened."},
    ]
    result = evaluate_communication(transcript)
    assert result.score >= 80
