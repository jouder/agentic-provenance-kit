from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
import duckdb
from mcp.server.fastmcp import FastMCP
from provenance_kit.provenance_lake import audit_left_anti_join
from provenance_kit.stats_guardrails import wilson_bounds

ROOT = Path(__file__).resolve().parents[2]
DEMO_EVENTS = ROOT / "examples" / "synthetic_regulatory_feed" / "regulatory_events.parquet"
DEMO_REGISTRY = ROOT / "examples" / "synthetic_regulatory_feed" / "entity_registry.parquet"

mcp = FastMCP("agentic-provenance-kit")


@mcp.tool()
def query_governed_slice(
    min_severity: float = 0.0,
    diff_state: str = "ALL",
    limit: int = 15,
) -> str:
    """Query synthetic regulatory lake with explicit OBSERVED/MODELED provenance, k/n denominator, and Wilson 95% CI."""
    con = duckdb.connect(":memory:")
    where = "1=1"
    params: list[Any] = []
    if diff_state.upper() != "ALL":
        where = "diff_state = ?"
        params.append(diff_state.upper())

    total_n, hit_k = con.execute(
        f"""
        SELECT
            COUNT(*) AS n,
            COALESCE(SUM(CASE WHEN severity_score >= ? THEN 1 ELSE 0 END), 0) AS k
        FROM read_parquet('{DEMO_EVENTS.as_posix()}')
        WHERE {where}
        """,
        [min_severity, *params],
    ).fetchone()

    rows = con.execute(
        f"""
        SELECT event_id, entity_name, jurisdiction, diff_state, severity_score, weighted_polarity
        FROM read_parquet('{DEMO_EVENTS.as_posix()}')
        WHERE {where} AND severity_score >= ?
        ORDER BY severity_score DESC
        LIMIT ?
        """,
        [*params, min_severity, limit],
    ).fetchall()
    con.close()

    ci_lo, ci_hi = wilson_bounds(int(hit_k), int(total_n))
    return json.dumps(
        {
            "audited_at_utc": datetime.now(timezone.utc).isoformat(),
            "provenance_contract": "OBSERVED_METADATA + MODELED_SCORES",
            "observed_k": int(hit_k),
            "denominator_n": int(total_n),
            "rate_pct": round((int(hit_k) / int(total_n)) * 100.0, 2) if total_n else 0.0,
            "wilson_ci_95": [ci_lo, ci_hi],
            "sample_rows": [
                {
                    "event_id": r[0],
                    "entity_name": r[1],
                    "jurisdiction": r[2],
                    "diff_state": r[3],
                    "severity_score": r[4],
                    "weighted_polarity": r[5],
                }
                for r in rows
            ],
        },
        indent=2,
    )


@mcp.tool()
def run_step12_anti_join_audit() -> str:
    """Run Step 1.2 LEFT ANTI JOIN audit between regulatory events and entity registry."""
    res = audit_left_anti_join(DEMO_EVENTS, DEMO_REGISTRY, "entity_key", "entity_key")
    return json.dumps(res, indent=2)


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
