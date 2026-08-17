import argparse
import json
from pathlib import Path

from .schemas import ClinicalCase


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate a synthetic ClinicalSim-Eval case")
    parser.add_argument("case", type=Path)
    args = parser.parse_args()
    data = json.loads(args.case.read_text())
    case = ClinicalCase.from_dict(data)
    print(json.dumps({"case_id": case.id, "title": case.title, "status": "valid"}, indent=2))
