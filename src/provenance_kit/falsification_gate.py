from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from provenance_kit.stats_guardrails import wilson_bounds


@dataclass
class CandidateState:
    candidate_id: str
    stage: str  # S0_CANDIDATE | S1_ARTIFACT_READY | S2_BUYER_REACTED | S4_KILLED
    observed_k: int
    denominator_n: int
    created_at_utc: str
    kill_reason: str = ""


def evaluate_stage_gate(
    candidate: CandidateState,
    min_wilson_lower_bound: float = 0.45,
    max_s1_hours: float = 48.0,
    now_utc: datetime | None = None,
) -> CandidateState:
    """Enforce deterministic falsification & 48h buyer-reaction expiration clocks."""
    now = now_utc or datetime.now(timezone.utc)
    ci_lo, _ = wilson_bounds(candidate.observed_k, candidate.denominator_n)

    if candidate.stage == "S0_CANDIDATE":
        if ci_lo < min_wilson_lower_bound:
            candidate.stage = "S4_KILLED"
            candidate.kill_reason = f"WILSON_CI_LO_BELOW_GATE ({ci_lo:.3f} < {min_wilson_lower_bound:.3f})"
        else:
            candidate.stage = "S1_ARTIFACT_READY"
        return candidate

    if candidate.stage == "S1_ARTIFACT_READY":
        created = datetime.fromisoformat(candidate.created_at_utc)
        if now - created > timedelta(hours=max_s1_hours):
            candidate.stage = "S4_KILLED"
            candidate.kill_reason = f"S1_CLOCK_EXPIRED_>{max_s1_hours}H_WITHOUT_BUYER_REACTION"
    return candidate
