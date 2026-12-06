# AI Bubble Risk Monitor

An explainable scoring core for experimenting with market-risk indicators.
It maps nine user-supplied indicator levels to a configurable 0–100 score,
shows each weighted contribution, and calls out missing inputs.

> **Preview:** This release scores supplied values; it does not fetch live
> market data, validate the quality of an indicator, predict crashes, or give
> investment advice. Synthetic examples are invented solely to demonstrate
> the workflow.

## Why this project

Market risk is easier to discuss when assumptions and data gaps are visible.
This project makes the scoring model configurable and shows how incomplete
inputs change the result. It is a small public version of a larger local
monitoring project, with all personal portfolio analysis and private run data
removed.

## Quick start

Requires Python 3.11 or newer.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e .
bubblewatch --demo
```

To score your own indicator levels, copy the example JSON and edit only the
values you intend to use locally:

```bash
bubblewatch --input examples/indicators.synthetic.json --output report.json
```

Each indicator value must be an integer from 0 (lower risk signal) to 4
(higher risk signal), or `null` when unavailable. Weights and score-zone
boundaries are in `config.yaml`. When data is missing, remaining weights are
renormalized and the output identifies excluded indicators.

## Design

- **Configurable model:** weights and score zones live in YAML, not hidden in
  the implementation.
- **Traceable score:** output includes per-indicator level, weight, points,
  excluded inputs, and normalization warnings.
- **Offline example:** `--demo` uses deterministic invented values and needs
  no API key or network access.
- **Input validation:** invalid levels and malformed band configuration fail
  with an actionable error.

## Input format

```json
{
  "note": "Example values only",
  "indicators": {
    "valuation": 2,
    "trend_extension": null
  }
}
```

Unknown indicator names are ignored; configured indicators omitted or set to
`null` are reported as excluded. Indicator definitions and sources remain the
responsibility of the person preparing the input.

## Roadmap

- Add a separately configurable data-provider interface.
- Add a local history store and a compact HTML report.
- Add domain-specific validation and data provenance for each indicator.

## Limitations

The score is a heuristic summary, not a calibrated probability. Its usefulness
depends on indicator definitions, data quality, and chosen weights. The
example values are synthetic. No portfolio, holdings, or personal readings
are included in this repository.

## License

MIT. See [LICENSE](LICENSE).
