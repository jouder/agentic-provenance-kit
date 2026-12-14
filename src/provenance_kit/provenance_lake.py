from __future__ import annotations

from pathlib import Path
from typing import Any
import duckdb
from provenance_kit.stats_guardrails import wilson_bounds


def audit_left_anti_join(
    left_parquet: Path,
    right_parquet: Path,
    left_key: str,
    right_key: str,
) -> dict[str, Any]:
    """Step 1.2 Guardrail: Quantify MISSING_CLASS rows before any INNER JOIN."""
    con = duckdb.connect(":memory:")
    total_n = int(con.execute(f"SELECT COUNT(*) FROM read_parquet('{left_parquet.as_posix()}')").fetchone()[0])
    unmatched_k = int(
        con.execute(
            f"""
            SELECT COUNT(*)
            FROM read_parquet('{left_parquet.as_posix()}') l
            ANTI JOIN read_parquet('{right_parquet.as_posix()}') r
              ON CAST(l.{left_key} AS VARCHAR) = CAST(r.{right_key} AS VARCHAR)
            """
        ).fetchone()[0]
    )
    matched_k = total_n - unmatched_k
    ci_lo, ci_hi = wilson_bounds(unmatched_k, total_n)
    con.close()
    return {
        "provenance": "OBSERVED_STRUCTURAL_AUDIT",
        "total_population_n": total_n,
        "matched_k": matched_k,
        "missing_class_k": unmatched_k,
        "missing_class_rate": round(unmatched_k / total_n, 4) if total_n else 0.0,
        "missing_wilson_ci_95": [ci_lo, ci_hi],
        "gate_status": "PASS_ZERO_SILENT_DROP" if unmatched_k == 0 else "FLAGGED_MISSING_CLASS",
    }
