# agentic-provenance-kit

**Stop selling exhaust—sell the refinery.**

`agentic-provenance-kit` is an MCP (Model Context Protocol) governance server and DuckDB audit harness for agentic data pipelines. It prevents autonomous agents from hallucinating denominator certainty, silently dropping rows through unverified `INNER JOIN`s, or re-processing unchanged web snapshots.

Built out of a production local-first refinery (`74` z-std Parquet lakes, `6.56M+` rows, `213` commits), this kit enforces four deterministic gates before any LLM or downstream buyer consumes an analytical claim:

1. **Three-Tier Provenance Tagging (`OBSERVED` | `JOINED` | `MODELED`):** Every metric carries explicit lineage and denominator counts (`k/n`).
2. **Step 1.2 `LEFT ANTI JOIN` Missing-Data Gate:** Explicitly surfaces `MISSING_CLASS` rows dropped during entity or spatial joins instead of silently shrinking the denominator.
3. **Wilson 95% Confidence Intervals & Falsification Clocks:** Replaces raw percentages (`1/2 = 50%`) with Wilson score lower/upper bounds (`[0.0945, 0.9055]`) and enforces 48-hour empirical falsification windows (`S0` -> `S1_ARTIFACT_READY` / `S4_KILLED`).
4. **SHA-256 Temporal Diffing:** Hashes normalized payloads before invoking local or API inference, skipping redundant compute when source state has not changed.

---

## Quickstart (Tier 1 — MIT Open-Core)

### 1. Install
```bash
git clone https://github.com/jouder/agentic-provenance-kit.git
cd agentic-provenance-kit
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest -v
```

### 2. Run the MCP Server & Local Observatory
```bash
# Start the stdio MCP governance server
provenance-mcp

# Launch the local DuckDB provenance inspector
provenance-observatory --port 8090
```

---

## Agent Client Configuration (`mcpServers`)

### Claude Desktop (`claude_desktop_config.json`)
```json
{
  "mcpServers": {
    "agentic-provenance": {
      "command": "/path/to/agentic-provenance-kit/.venv/bin/provenance-mcp",
      "args": [],
      "env": {
        "PROVENANCE_DB_PATH": "/path/to/agentic-provenance-kit/data/provenance.duckdb",
        "PROVENANCE_STRICT_ANTI_JOIN": "true"
      }
    }
  }
}
```

### Cursor (`.cursor/mcp.json`)
```json
{
  "mcpServers": {
    "agentic-provenance": {
      "command": "${workspaceFolder}/.venv/bin/provenance-mcp",
      "args": []
    }
  }
}
```

### Gemini CLI (`~/.gemini/settings.json`)
```json
{
  "mcpServers": {
    "agentic-provenance": {
      "command": "/path/to/agentic-provenance-kit/.venv/bin/provenance-mcp",
      "args": []
    }
  }
}
```

---

## Tier 1 vs. Tier 2: Architecture & Packaging

| Capability | Tier 1: Open-Core Kit (MIT — Free) | Tier 2: Governed Blueprint & Observatory ($299–$499) |
|---|---|---|
| **Core Provenance Primitives** | `OBSERVED` / `JOINED` / `MODELED`  schema & decorators | Full multi-lake DuckDB + ZSTD Parquet partition architecture |
| **Join & Denominator Audits** | Step 1.2 `LEFT ANTI JOIN` check + Wilson 95% CI calculator | Automated `S0` -> `S4_KILLED` falsification state machine & CI gates |
| **MCP Tool Surface** | Core audit & Wilson bound tools (`provenance-mcp`) | Bi-directional Google Sheets / Webhook approval bridge & audit log |
| **Temporal Change Detection** | SHA-256 payload diffing (`skip_unchanged`) | Scheduled systemd / cron passive sensor daemons + drift alerts |
| **Operator UI** | CLI / minimal JSON inspector (`provenance-observatory`) | Full Track B Canvas Observatory UI (`k/nk` & `MISSING_CLASS` slicers) |

---

## Verification Benchmark (Production Baseline)
- **Step 1.2 Anti-Join Gate:** Caught `5/50` z( `10.0%`) unmapped `MISSING_CLASS` rows prior to downstream aggregation.
- **Wilson 95% Guardrail:** Flagged `1/2` (`50.0%`, 95% CI `[0.0945, 0.9055]`) vs. `6/9` (`66.7%`, 95% CI `[0.3542, 0.8794]`) before capital or outreach allocation.
- +*SHA-256 Temporal Diff:** Reduced duplicate LLM inference calls on unchanged DOM/filing snapshots.

## License
MIT License — see `LICENSE` for details.

---

### Need the Full Track B Observatory & SHA-256 Diff Blueprint?
Get the complete production FastAPI + Canvas Observatory UI, automated `S0 -> S4_KILLED` state machine, `systemd` sensor templates, and Google Sheets approval bridge in the **[Tier 2 Governed Blueprint & Observatory Pack](https://buy.polar.sh/polar_cl_884U9jVbtgbm9fBiGnwOGXtMWBVISjfqByaiS38lGzU)**.

## Case Studies

- **Live Production Case Study:** [Killing a False-Positive Short (`NOC`) via Wilson 95% Lower Bounds](docs/CASE_STUDY_WILSON_GUARDRAIL.md)
