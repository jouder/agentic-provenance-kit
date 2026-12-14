# Live Production Audit: Killing a False-Positive Short via Wilson 95% Lower Bounds

## Executive Summary
Most LLM research pipelines blend noisy web text with structured regulatory filings, merge private companies onto public tickers, and size positions off raw win rates. Using the deterministic provenance guardrails in `agentic-provenance-kit`, our live signal-stitching engine (`data-refinery`) evaluated 7 public equities across `37` `[OBSERVED]` regulatory/workforce filings and `73` `[OBSERVED]` passive RSS news observations:

- **Portfolio Action:** Deployed **`7.44%`** total fractional Kelly bearish sizing across two multi-source convergent names—**`BA` (`5.03%`)** and **`TTD` (`2.41%`)**—while holding **`92.56%`** in cash reserve.
- **False-Positive Shield (`NOC` Case Study):** Northrop Grumman (`NOC`, CIK `0001133421`) initially cleared `S1_BUDGET_APPROVED` at `3.28%` Kelly on structural filings alone (`wf_n = 5`). Once live ticker-specific RSS sentiment completed (`0 / 10` bearish headlines, `+0.5002` mean weighted polarity), `NOC`'s combined ratio shifted to `5 / 15`, dropping its Wilson 95% lower bound from `0.5655` to `0.1518` and flipping its gate state to `S4_KILLED_INSUFFICIENT_EDGE` (`0.00%` allocation).
- **Private-Entity Isolation:** `LEFT ANTI JOIN` missing-data audits mapped `27 / 37` workforce records and `43 / 73` news records to canonical SEC tickers while quarantining `30` `UNMAPPED_PRIVATE` records with zero cross-contamination.

## Verified Ledger Snapshot (`2026-12-14T20:34:41Z`)

| Ticker | Lineage | Structural (`wf_n`) | Sentiment (`sent_k / sent_n`) | Combined (`k_eff / n_eff`) | Wilson 95% Low | Fractional Kelly | Gate State |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`BA`** | `JOINED_EXACT_SEC` | `5` | `7 / 9` | `12 / 14` | `0.6006` | `5.03%` | `S1_BUDGET_APPROVED` |
| **`TTD`** | `JOINED_TOKEN_PREFIX` | `7` | `5 / 8` | `12 / 15` | `0.5481` | `2.41%` | `S1_BUDGET_APPROVED` |
| **`RTX`** | `JOINED_EXACT_SEC` | `5` | `0 / 1` | `5 / 6` | `0.4365` | `0.00%` | `S4_KILLED_INSUFFICIENT_EDGE` |
| **`NOC`** | `JOINED_EXACT_SEC` | `5` | `0 / 10` | `5 / 15` | `0.1518` | `0.00%` | `S4_KILLED_INSUFFICIENT_EDGE` |
| **`LHX`** | `SENTIMENT_ONLY` | `0` | `1 / 7` | `1 / 7` | `0.0257` | `0.00%` | `S4_KILLED_INSUFFICIENT_EDGE` |
| **`GD`** | `SENTIMENT_ONLY` | `0` | `0 / 6` | `0 / 6` | `0.0000` | `0.00%` | `S4_KILLED_INSUFFICIENT_EDGE` |
| **`LMT`** | `SENTIMENT_ONLY` | `0` | `0 / 2` | `0 / 2` | `0.0000` | `0.00%` | `S4_KILLED_INSUFFICIENT_EDGE` |
