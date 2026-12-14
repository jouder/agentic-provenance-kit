from __future__ import annotations

import hashlib
from datetime import datetime
from typing import Any


def compute_sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8", errors="ignore")).hexdigest()


def classify_temporal_diff(
    item_key: str,
    raw_text: str,
    new_polarity: float,
    observed_at_iso: str,
    prior_by_hash: dict[str, dict[str, Any]],
    prior_by_key: dict[str, dict[str, Any]],
) -> dict[str, Any]:
    """Classify incoming stream record as UNCHANGED (0 LLM cost), MODIFIED_DIFF, or NEW_SIGNAL."""
    sha = compute_sha256(raw_text)
    if sha in prior_by_hash:
        return {
            "passage_sha256": sha,
            "diff_state": "UNCHANGED",
            "skip_llm": True,
            "delta_polarity": 0.0,
            "velocity_24h": 0.0,
        }

    prior = prior_by_key.get(item_key)
    if not prior:
        return {
            "passage_sha256": sha,
            "diff_state": "NEW_SIGNAL",
            "skip_llm": False,
            "delta_polarity": 0.0,
            "velocity_24h": 0.0,
        }

    prev_pol = float(prior.get("weighted_polarity") or 0.0)
    delta = round(new_polarity - prev_pol, 4)
    vel_24h = 0.0
    if prior.get("retrieved_at"):
        t0 = datetime.fromisoformat(str(prior["retrieved_at"]))
        t1 = datetime.fromisoformat(observed_at_iso)
        hours = max(0.01, (t1 - t0).total_seconds() / 3600.0)
        vel_24h = round((delta / hours) * 24.0, 4)

    return {
        "passage_sha256": sha,
        "prev_sha256": prior.get("passage_sha256", ""),
        "diff_state": "MODIFIED_DIFF",
        "skip_llm": False,
        "delta_polarity": delta,
        "velocity_24h": vel_24h,
    }
