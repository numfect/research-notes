# Technical figures · NR-2026-12-23, revision 2.0

[Home](README.md) · [Polski](CHARTS.pl.md) · [Method and numerical results](REPORT-2026-12-23.md) · [Source aggregates](research-evidence-20261223.json)

| Figure | Question addressed | Evidence class |
|---|---|---|
| F01 | How much history was processed at measured checkpoints? | Observed counts |
| F02 | Did measured p95 meet the trial latency limit? | Controlled trial |
| F03 | How does assumed cost affect net replay results? | Historical hypothetical outcomes |
| F04 | What happened in separate two-hour development samples? | Historical hypothetical outcomes |

## F01 — collection progress
![F01](analysis-20261223-collection-en.png)

Points are snapshots at logged times; lines connect observations, not a continuous measured series. The lower axis is blocks, not candles.

## F02 — hourly latency
![F02](analysis-20261223-latency-en.png)

One measured percentile compared with its protocol limit. The raw distribution is not published.

## F03 — cost sensitivity
![F03](analysis-20261223-cost-en.png)

Hypothetical sums at fixed notional without compounding. The sample was reused in development, not independent final validation.

## F04 — separate two-hour replays
![F04](analysis-20261223-context-en.png)

Two separate evaluation samples. Counts in parentheses are hypothetical entries, not independent trades. No evidence of confirmed edge.

[Archived educational figures (fictional data)](https://github.com/numfect/research-notes/blob/847c054376a5d981a124ea3b4c9232e2e9bf639c/CHARTS.md)
