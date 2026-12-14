from __future__ import annotations

from pathlib import Path
import duckdb
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import uvicorn
from provenance_kit.provenance_lake import audit_left_anti_join
from provenance_kit.stats_guardrails import wilson_bounds

ROOT = Path(__file__).resolve().parents[2]
DEMO_EVENTS = ROOT / "examples" / "synthetic_regulatory_feed" / "regulatory_events.parquet"
DEMO_REGISTRY = ROOT / "examples" / "synthetic_regulatory_feed" / "entity_registry.parquet"

app = FastAPI(title="Agentic Provenance Kit — Operator Observatory")


@app.get("/api/telemetry")
def api_telemetry() -> dict:
    con = duckdb.connect(":memory:")
    total_n, high_k = con.execute(
        f"SELECT COUNT(*), SUM(CASE WHEN severity_score >= 0.70 THEN 1 ELSE 0 END) FROM read_parquet('{DEMO_EVENTS.as_posix()}')"
    ).fetchone()
    strata = con.execute(
        f"""
        SELECT diff_state, COUNT(*) AS n, ROUND(AVG(severity_score), 3) AS mean_sev
        FROM read_parquet('{DEMO_EVENTS.as_posix()}')
        GROUP BY 1 ORDER BY 2 DESC
        """
    ).fetchall()
    top_rows = con.execute(
        f"""
        SELECT event_id, entity_name, jurisdiction, diff_state, severity_score
        FROM read_parquet('{DEMO_EVENTS.as_posix()}')
        ORDER BY severity_score DESC LIMIT 12
        """
    ).fetchall()
    con.close()
    ci_lo, ci_hi = wilson_bounds(int(high_k), int(total_n))
    anti_join = audit_left_anti_join(DEMO_EVENTS, DEMO_REGISTRY, "entity_key", "entity_key")
    return {
        "k": int(high_k),
        "n": int(total_n),
        "wilson_ci_95": [ci_lo, ci_hi],
        "step12_audit": anti_join,
        "strata": [{"diff_state": s[0], "n": int(s[1]), "mean_severity": s[2]} for s in strata],
        "top_entities": [
            {"event_id": r[0], "entity": r[1], "jurisdiction": r[2], "diff_state": r[3], "severity": r[4]}
            for r in top_rows
        ],
    }


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    return """<!doctype html>
<html><head><meta charset="utf-8"><title>Provenance Kit Observatory</title>
<style>
  body { background:#0b0f17; color:#e5e7eb; font-family:ui-monospace,monospace; padding:24px; }
  .card { background:#111827; border:1px solid #1f2937; border-radius:8px; padding:16px; margin-bottom:16px; }
  .badge { padding:2px 8px; border-radius:4px; font-size:12px; }
  .obs { background:#064e3b; color:#6ee7b7; } .mod { background:#78350f; color:#fcd34d; }
  table { width:100%; border-collapse:collapse; margin-top:8px; }
  td, th { text-align:left; padding:8px; border-bottom:1px solid #1f2937; }
</style></head><body>
  <h2>AGENTIC PROVENANCE KIT // GOVERNED OPERATOR OBSERVATORY</h2>
  <div id="summary" class="card">Loading telemetry...</div>
  <div class="card"><h3>TOP ANOMALIES & PROVENANCE LEDGER</h3><table id="ledger"></table></div>
<script>
fetch('/api/telemetry').then(r=>r.json()).then(d=>{
  document.getElementById('summary').innerHTML =
    `<b>High-Severity Rate:</b> ${d.k}/${d.n} (Wilson 95% CI: [${d.wilson_ci_95[0]}, ${d.wilson_ci_95[1]}]) &nbsp;|&nbsp; ` +
    `<b>Step 1.2 Anti-Join Missing Class:</b> ${d.step12_audit.missing_class_k}/${d.step12_audit.total_population_n} (${d.step12_audit.gate_status})`;
  let rows = '<tr><th>EVENT ID</th><th>ENTITY</th><th>JURISDICTION</th><th>DIFF STATE</th><th>SEVERITY</th><th>PROVENANCE</th></tr>';
  d.top_entities.forEach(e=>{
    rows += `<tr><td>${e.event_id}</td><td>${e.entity}</td><td>${e.jurisdiction}</td><td>${e.diff_state}</td><td>${e.severity}</td><td><span class="badge obs">OBSERVED</span> <span class="badge mod">MODELED</span></td></tr>`;
  });
  document.getElementById('ledger').innerHTML = rows;
});
</script></body></html>"""


def run_cli() -> None:
    uvicorn.run("provenance_kit.observatory_app:app", host="127.0.0.1", port=8095, reload=False)


if __name__ == "__main__":
    run_cli()
