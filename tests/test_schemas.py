from clinicalsim_eval.schemas import ClinicalCase


def test_case_requires_core_fields():
    case = ClinicalCase.from_dict({
        "id": "resp-001",
        "title": "Breathlessness",
        "demographics": {"age": 67, "sex": "male"},
        "presenting_complaint": "Increasing breathlessness",
        "history": {"duration": "3 days"},
        "emotional_state": "anxious",
        "red_flags": ["severe breathlessness"],
        "expected_information": ["smoking history"],
    })
    assert case.id == "resp-001"
    assert case.demographics["age"] == 67
