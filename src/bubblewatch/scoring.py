"""Weighted scoring and validation for 0–4 indicator levels."""

from __future__ import annotations

from collections.abc import Mapping


def band_score(value: float, edges: list[float], *, reverse: bool = False) -> int:
    """Map a value to levels 0–4 using four ascending inclusive band edges."""
    if len(edges) != 4 or edges != sorted(edges):
        raise ValueError("exactly four ascending band edges are required")
    level = sum(value >= edge for edge in edges)
    return 4 - level if reverse else level


def score_indicators(
    indicators: Mapping[str, int | None],
    weights: Mapping[str, int],
    zones: Mapping[str, int],
) -> dict:
    """Score available indicators; disclose missing data and renormalization."""
    if not weights or any(weight < 0 for weight in weights.values()):
        raise ValueError("weights must be a non-empty mapping of non-negative values")
    if sum(weights.values()) <= 0:
        raise ValueError("at least one weight must be positive")
    if not zones or list(zones.values()) != sorted(zones.values()):
        raise ValueError("zone upper bounds must be in ascending order")

    used: dict[str, dict[str, float | int]] = {}
    excluded: list[str] = []
    for name, weight in weights.items():
        level = indicators.get(name)
        if level is None:
            excluded.append(name)
            continue
        if isinstance(level, bool) or not isinstance(level, int) or not 0 <= level <= 4:
            raise ValueError(f"{name} must be an integer from 0 to 4, or null")
        used[name] = {"level": level, "weight": weight, "points": weight * level / 4}

    total_weight = sum(item["weight"] for item in used.values())
    if total_weight == 0:
        return {
            "score": None,
            "zone": None,
            "contributions": {},
            "excluded": excluded,
            "used_weight": 0,
            "warnings": ["No indicator data; score was not computed."],
        }

    raw = sum(item["points"] for item in used.values())
    score = round(raw * 100 / total_weight, 1)
    zone = next((name for name, upper in zones.items() if score <= upper), next(reversed(zones)))
    warnings = []
    if excluded:
        warnings.append(
            f"Excluded {', '.join(excluded)}; remaining weights were normalized "
            f"from {total_weight} to 100."
        )
    return {
        "score": score,
        "zone": zone,
        "contributions": used,
        "excluded": excluded,
        "used_weight": total_weight,
        "warnings": warnings,
    }
