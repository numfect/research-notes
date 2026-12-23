# NUMFECT / RAVEXIS

**English** · [Polski](README.pl.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-br.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-cn.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Kiswahili](README.sw.md) · [isiZulu](README.zu.md)

**NR-2026-12-23 | Revision 3.0 | LAB / PAPER | 23 Dec 2026**

[Results and methodology](REPORT-2026-12-23.md) · [Figures F01–F04](CHARTS.md) · [Data](research-evidence-20261223.json) · [Verifier](verify_public_report.py)

## 01 — MEASUREMENT REGISTER

| ID | Measurement | Result | Status |
|---|---|---:|---|
| E01 | Saved hourly Spot candles, 16:51:44 CET | 2,045,973 | In progress |
| E02 | Processed / planned blocks | 2,206 / 4,446 (49.62%) | Incomplete coverage |
| E03 | Eligible hours in collection trial | 46 / 46 | PASS |
| E04 | Collection latency p95 / limit | 15.202 / 60 s | PASS |
| E05 | Snapshot integrity / restoration | 2 / 2 | PASS |
| E06 | Selected offline LAB tests | 427 / 427 | Developer PASS; independent QA pending |
| E07 | Selected test-suite runtime | 30.577 s | LAB measurement |
| E08 | BTC PAPER candles, 16:07 CET | 161 | Observation |
| E09 | PAPER decisions settled | 18 / 18 | 0 pending |
| E10 | Exchange orders in these trials | 0 | PAPER/LAB |
| E11 | Public aggregate checks | 9 / 9 | Consistency PASS |
| E12 | Trading edge qualification | NOT CONFIRMED | BLOCK |

## 02 — DATA

| Category | Count |
|---|---:|
| Active pairs in plan | 494 |
| Complete blocks | 2,090 |
| Partial blocks | 34 |
| No-data blocks | 82 |
| Pending blocks | 2,240 |
| Theoretical ceiling 365 days × 24 h × 494 | 4,327,440 records |

![F01 — observed progress and block partition](analysis-20261223-collection-en.png)

![F02 — p95 versus threshold](analysis-20261223-latency-en.png)

## 03 — HISTORICAL RESULTS AND COSTS

BTC Spot, 2026; 7,944 evaluation observations, one-hour horizon, PLN 50 notional/entry, 1×, no compounding.

| Variant | Entries | Gross PLN | Net 10 bps | Net 20 bps |
|---|---:|---:|---:|---:|
| Price | 30 | +3.34 | +1.84 | +0.34 |
| Price + calendar | 38 | −0.73 | −2.63 | −4.53 |
| WAIT | 0 | 0.00 | 0.00 | 0.00 |

![F03 — results at 0, 10 and 20 bps](analysis-20261223-cost-en.png)

![F04 — two-hour outcomes in separate 2025 and 2026 samples](analysis-20261223-context-en.png)

**All monetary results are hypothetical equal-notional sums after modeled costs, not portfolio returns.** Development-reused data. No guarantee of profit, no real orders, no independently qualified edge.

## 04 — TESTS AND LIMITS

| Criterion | Result |
|---|---|
| Candle-window validation | PASS within scope |
| Durable decision and settlement records | PASS within scope |
| Simulated rejection when purchase exceeds available cash | PASS |
| Independent whole-engine audit | PENDING |
| Controlled server restart test | NOT RUN |
| Complete data and model-training qualification | PENDING |
| REAL / LIVE | BLOCK |

[Full evidence register](REPORT-2026-12-23.md) · [Public evidence verifier: 9/9](verify_public_report.py)
