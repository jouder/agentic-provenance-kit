#!/usr/bin/env python3
"""Budgeted Fractional-Kelly Portfolio Sizer Gated by Wilson 95% Lower Bound."""
from __future__ import annotations

import math


def wilson_bounds(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n <= 0:
        return (0.0, 0.0)
    p = k / n
    denom = 1.0 + (z * z) / n
    center = p + (z * z) / (2.0 * n)
    spread = z * math.sqrt((p * (1.0 - p) + (z * z) / (4.0 * n)) / n)
    return (round(max(0.0, (center - spread) / denom), 4), round(min(1.0, (center + spread) / denom), 4))


def size_budgeted_thesis(
    total_budget_usd: float,
    observed_k: int,
    denominator_n: int,
    payoff_ratio_b: float = 2.0,
    kelly_fraction: float = 0.25,
    max_position_pct: float = 0.10,
) -> dict[str, float | int | str]:
    """Compute conservative position sizing using Wilson 95% lower bound p_low."""
    ci_lo, ci_hi = wilson_bounds(observed_k, denominator_n)
    q_high = 1.0 - ci_lo
    # Kelly criterion f* = p - (q / b), evaluated conservatively at ci_lo
    raw_kelly = ci_lo - (q_high / max(0.1, payoff_ratio_b))
    if raw_kelly <= 0.0:
        return {
            "decision": "S4_KILLED_INSUFFICIENT_EDGE",
            "observed_k": observed_k,
            "denominator_n": denominator_n,
            "wilson_ci_lo": ci_lo,
            "wilson_ci_hi": ci_hi,
            "allocated_usd": 0.0,
            "allocation_pct": 0.0,
        }
    capped_pct = min(max_position_pct, raw_kelly * kelly_fraction)
    return {
        "decision": "S1_BUDGET_APPROVED",
        "observed_k": observed_k,
        "denominator_n": denominator_n,
        "wilson_ci_lo": ci_lo,
        "wilson_ci_hi": ci_hi,
        "allocated_usd": round(total_budget_usd * capped_pct, 2),
        "allocation_pct": round(capped_pct * 100.0, 2),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(size_budgeted_thesis(total_budget_usd=5000.0, observed_k=22, denominator_n=26, payoff_ratio_b=2.2), indent=2))
