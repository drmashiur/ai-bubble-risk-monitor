"""Command-line interface for reproducible indicator scoring."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import yaml

from bubblewatch.scoring import score_indicators


def demo_data() -> dict:
    return {
        "indicators": {
            "valuation": 3,
            "trend_extension": 2,
            "volatility_regime": 1,
            "relative_momentum": 3,
            "capital_efficiency": 2,
            "financing_links": 2,
            "credit_exposure": 1,
            "speculative_positioning": 2,
            "analyst_dispersion": 2,
        },
        "note": "Invented example levels for demonstrating the scoring workflow.",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Score supplied market-risk indicator levels.")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--demo", action="store_true", help="use deterministic synthetic values")
    source.add_argument("--input", type=Path, help="JSON file containing indicator levels")
    repository_config = Path(__file__).resolve().parents[2] / "config.yaml"
    parser.add_argument("--config", type=Path, default=repository_config)
    parser.add_argument("--output", type=Path, help="write JSON result to this path")
    args = parser.parse_args()

    with args.config.open(encoding="utf-8") as handle:
        config = yaml.safe_load(handle)
    payload = demo_data() if args.demo else json.loads(args.input.read_text(encoding="utf-8"))
    result = score_indicators(payload.get("indicators", {}), config["weights"], config["zones"])
    report = {"input_note": payload.get("note"), **result}
    rendered = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")


if __name__ == "__main__":
    main()
