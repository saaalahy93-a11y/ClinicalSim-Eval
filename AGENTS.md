# ClinicalSim-Eval Agent Instructions

## Purpose
ClinicalSim-Eval evaluates LLM-based simulated patients.

## Development rules
- Never introduce real patient data.
- All example clinical cases must be synthetic.
- Add tests before behavioural changes.
- Preserve deterministic evaluation where practical.
- Keep provider integrations modular.
- Do not introduce proprietary ClinicalSimAI content.

## Commands
Install: `pip install -e ".[dev]"`

Test: `pytest`

Lint: `ruff check .`

Example: `clinicalsim-eval examples/cases/respiratory.json`
