"""CLI runner for AI-Health-Assistant datasets, benchmarks, and predictions."""

import argparse
import json
from pathlib import Path
from typing import List, Optional

from src.health_assistant.config import CONDITION_METADATA, get_config
from src.health_assistant.data_loader import compute_dataset_summary
from src.health_assistant.evaluator import evaluate_all
from src.health_assistant.service import HealthAssistantService


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="AI Health Assistant CLI")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("datasets", help="Show dataset statistics")
    sub.add_parser("evaluate", help="Evaluate classifiers on stratified splits")
    pred = sub.add_parser("predict", help="Predict risk from a JSON payload file or inline JSON")
    pred.add_argument("--condition", choices=sorted(CONDITION_METADATA.keys()), required=True)
    pred.add_argument("--input-json", required=True, help="Inline JSON payload or path to a JSON file")

    args = parser.parse_args(argv)
    cfg = get_config()

    if args.command == "datasets":
        print(json.dumps({c: compute_dataset_summary(c, cfg.dataset_dir) for c in CONDITION_METADATA}, indent=2))
        return 0
    if args.command == "evaluate":
        print(json.dumps(evaluate_all(cfg), indent=2))
        return 0

    raw = args.input_json
    payload = json.loads(Path(raw).read_text(encoding="utf-8")) if Path(raw).is_file() else json.loads(raw)
    result = HealthAssistantService(cfg=cfg).predict(args.condition, payload)
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
