from datetime import datetime, timedelta, timezone
from pathlib import Path
from provenance_kit.falsification_gate import CandidateState, evaluate_stage_gate
from provenance_kit.provenance_lake import audit_left_anti_join
from provenance_kit.stats_guardrails import wilson_bounds
from provenance_kit.temporal_diff import classify_temporal_diff, compute_sha256

ROOT = Path(__file__).resolve().parents[1]
EVENTS = ROOT / "examples" / "synthetic_regulatory_feed" / "regulatory_events.parquet"
REGISTRY = ROOT / "examples" / "synthetic_regulatory_feed" / "entity_registry.parquet"


def test_step12_anti_join_catches_missing_classes() -> None:
    res = audit_left_anti_join(EVENTS, REGISTRY, "entity_key", "entity_key")
    assert res["total_population_n"] == 50
    assert res["missing_class_k"] == 5
    assert res["gate_status"] == "FLAGGED_MISSING_CLASS"


def test_wilson_bounds_and_falsification_clock() -> None:
    lo, hi = wilson_bounds(22, 26)
    assert 0.65 < lo < 0.70
    assert hi > 0.90

    expired = CandidateState(
        candidate_id="test_moon",
        stage="S1_ARTIFACT_READY",
        observed_k=22,
        denominator_n=26,
        created_at_utc=(datetime.now(timezone.utc) - timedelta(hours=50)).isoformat(),
    )
    out = evaluate_stage_gate(expired, max_s1_hours=48.0)
    assert out.stage == "S4_KILLED"


def test_temporal_diff_skips_unchanged_sha256() -> None:
    txt = "Sample regulatory notice text"
    sha = compute_sha256(txt)
    res = classify_temporal_diff("k1", txt, -0.4, "2026-12-13T14:00:00+00:00", {sha: {"passage_sha256": sha}}, {})
    assert res["diff_state"] == "UNCHANGED"
    assert res["skip_llm"] is True
