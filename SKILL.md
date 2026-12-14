---
name: agentic-provenance-kit
description: Enforce strict OBSERVED/JOINED/MODELED provenance tagging, Step 1.2 LEFT ANTI JOIN missing-class checks, Wilson 95% confidence bounds, and S0-to-S4 falsification gates on DuckDB/Parquet lakes and MCP tools.
---

# Agentic Provenance & Governed Data-Product Rules

Whenever you query DuckDB/Parquet lakes, synthesize metrics, or serve data through MCP tools:

1. **Inline Provenance Tagging:** Label every metric, column, or claim inline as `[OBSERVED]` (primary record/URI), `[JOINED]` (cross-walked key), or `[MODELED]` (LLM/statistical inference). Never present modeled scores as observed facts.
2. **Step 1.2 Anti-Join Guardrail:** Never execute an `INNER JOIN` across entity registries without first running a `LEFT ANTI JOIN` to emit explicit `MISSING_CLASS` / `UNMAPPED_PRIVATE` counts and percentages.
3. **Calibrated Uncertainty:** Never report a rate or percentage without its exact `k / n` denominator and Wilson 95% confidence interval (`[ci_lo, ci_hi]`). Gate downstream actions or sizing on the conservative lower bound (`ci_lo`).
4. **Falsification & Kill Discipline:** Track candidate hypotheses from `S0` -> `S1_ARTIFACT_READY` -> `S2_VALIDATED`, and auto-terminate weak or unverified theses to `S4_KILLED`.
