# Project Context: Agentic Provenance Kit

This repository implements a governed data-product refinery over DuckDB and ZSTD Parquet.
- Read `SKILL.md` before writing SQL queries, MCP tool handlers, or analytical summaries.
- All joins must pass `provenance_kit.provenance_lake.audit_left_anti_join` before inner-joining.
- All statistical claims must pass `provenance_kit.stats_guardrails.wilson_bounds`.
