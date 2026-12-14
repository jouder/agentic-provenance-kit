# Tier 2 Product Listing Copy (Gumroad / Lemon Squeezy)

**Title:** Governed Agentic Data Refinery Blueprint & Observatory UI (DuckDB + MCP + Wilson CI)  
**Subtitle:** Stop letting LLMs hallucinate certainty from silent INNER JOINs. Deploy a deterministic provenance, anti-join, and confidence-interval architecture in under an hour.  
**Price:** $349 (Launch Tier: $299–$499)

### The Problem: Your Agent Pipeline Is Selling Exhaust
Most AI data pipelines wrap an LLM around raw scrapes or SQL tables, run an unverified `INNER JOIN`, and present `1/2 = 50%` with the same confidence as `600/1,200 = 50%`. When an `INNER JOIN` silently drops 18% of your entities—or an LLM re-scores an unchanged webpage every night—you burn tokens and ship unverified numbers to buyers.

### What You Get in the Tier 2 Blueprint & Observatory Kit
1. **Production DuckDB + ZSTD Parquet Governance Schema:** Ready-to-run DDL and Python pipelines separating `OBSERVED`, `JOINED`, and `MODEDED  layers with strict `k/n` denominators.
2. **Step 1.2 `LEFT ANTI JOIN` Audit Harness:** Automatically quarantines `MISSING_CLASS` entities so dropped rows never silently inflate conversion or risk rates.
3. **48-Hour Falsification Clock Engine (`S0` -> `S4_KILLED`):** Kill weak data hypotheses automatically using Wilson 95% lower-bound thresholds before spending outreach or compute budget.
4. **SHA-256 Passive Sensor & Diff Daemon:** Systemd timers and hash-gated diffing scripts that skip LLM inference whenever source text hasn't changed.
5. **Track B Operator Observatory UI (FastAPI + Canvas):** Visual slicer dashboard for inspecting Wilson bounds, `MISSING_CLASS` leakage, and temporal drift across every dataset.
6. **Full `SKILL.md` Agent Ruleset:** Drop-in instructions for Claude Code, Cursor, and Gemini CLI so your coding agents enforce provenance rules automatically.

---

# Technical Launch Post (X / LinkedIn / Hacker News)

**Headline:** Why we stopped letting LLMs write INNER JOINs on DuckDB—and built a deterministic provenance & Wilson CI MCP server instead

Over the last few months, we built an autonomous B2B intelligence refinery on a local Linux box (`74` z-std Parquet lakes, `6.56M+` rows, local `qwen2.5:32b` + DuckDB).

Early on, our agents kept making three silent statistical mistakes that look fine in a demo and fail in production:

1. **Silent Denominator Shrinkage (`INNER JOIN` blindness):** When joining entity filings against geographic or industry tables, an `INNER JOIN` quietly drops unmatched rows. If 15% of adverse records fail to join, your reported risk rate is wrong—and nobody notices because the query succeeded.
2. **Small-`n` Mirage (`1/2 = 50%`):** An agent sees `1` z adverse signal out of `2` observations (`50.0%`) and ranks it above `6` out of `9` (`66.7%`) or `45` out of `80` (`56.3%`). Without a lower-bound penalty, low-sample noise hijacks downstream decisions.
3. **Token Burn on Unchanged State:** Running LLM extraction on scheduled web/filing monitors even when the underlying payload hasn't changed by a single byte.

So we extracted the governance layer into a standalone MCP server (`agentic-provenance-kit`):

- **Mandatory Step 1.2 `LEFT ANTI JOIN:** Every join must first run a `LEFT ANTI JOIN` to count and tag `MISSING_CLASS` rows before any aggregate is computed.
- **Wilson 95% Score Intervals on Every Rate:** Every `k/n` ratio is paired with its Wilson 95% CI (`1/2` -> `[0.0945, 0.9055]` vs. `6/9`-> `[0.3542, 0.8794]`). Downstream ranking and capital allocation gates read the **Wilson lower bound**, never the raw point estimate.
- **Three-Tier Lineage Tags:** Every cell is stamped `OBSERVED` (raw source), `JOINED` (deterministic crosswalk), or `MODEDED  (LLM/statistical inference).
- **SHA-256 Temporal Diff Gate:** Payloads are normalized and hashed before model invocation; unchanged hashes short-circuit immediately.

We open-sourced the core MCP server and DuckDB audit primitives under MIT (`agentic-provenance-kit`) so any Claude Desktop, Cursor, or Gemini CLI workflow can enforce deterministic data hygiene out of the box.
