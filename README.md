# NUMFECT / RAVEXIS — engineering research report

**English** · [Polski](README.pl.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-br.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-cn.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Kiswahili](README.sw.md) · [isiZulu](README.zu.md)

**Report NR-2026-12-23 · revision 2.0 · LAB/PAPER · edge not confirmed**

[Technical report and methodology](REPORT-2026-12-23.md) · [Figures F01–F04](CHARTS.md) · [Aggregate data](research-evidence-20261223.json) · [Public evidence verifier](verify_public_report.py)

## 1. Evidence register

| ID | Measurement | Result | Assessment |
|---|---|---:|---|
| E01 | Spot history collection (16:51:44 CET snapshot) | 2,045,973 candle records; 2,206/4,446 blocks | Incomplete |
| E02 | Eligible hourly collection checks | 46/46, p95 = 15.202 s | PASS within trial scope |
| E03 | Snapshot integrity and restoration | PASS | Controlled server restart not performed |
| E04 | Selected LAB test suite | 427/427, rerun 30.577 s | Developer PASS; independent review pending |
| E05 | Separate BTC PAPER stream | 18/18 settled, 0 exchange orders | Technical settlement observation, not financial return |
| E06 | Historical decision replays | Positive and negative hypothetical results after modeled costs | EDGE NOT CONFIRMED |

The evidence items are measured over different scopes and time windows. They are not combined into a single readiness score.

## 2. F01 — observed data progress and coverage

![F01: observed records and block status](analysis-20261223-collection-en.png)

**Interpretation:** saved records increased after resumption. 49.62% refers to processed blocks, including 34 partial and 82 no-data blocks. It is not complete historical coverage. 2,240 blocks remain pending.

## 3. F02 — timing in the controlled collection trial

![F02: p95 15.202 s against 60 s criterion](analysis-20261223-latency-en.png)

**Interpretation:** measured p95 met the protocol threshold, and 46/46 eligible observations were timely. A short collection trial does not establish long-term reliability or live trading readiness.

## 4. F03 — sensitivity to modeled costs, BTC 2026

![F03: hypothetical results at 0, 10 and 20 bps](analysis-20261223-cost-en.png)

**Interpretation:** the price-only variant returned a hypothetical +1.84 PLN at 10 bps and +0.34 PLN at 20 bps. The calendar variant was negative before costs. The shared sample is 7,944 observations; 30 and 38 hypothetical entries, respectively, at PLN 50 notional. Not a portfolio return; the sample was reused in development. Edge not confirmed.

## 5. F04 — negative results, two distinct evaluation samples

![F04: cost sensitivity of two-hour replays on separate samples](analysis-20261223-context-en.png)

**Interpretation:** all shown two-hour variants were negative under the assumed costs. The samples are separate, not one experiment; this does not establish that every possible model loses.

## 6. Research decisions and gates

- **Data:** finish and audit the current history, record gaps, then expand to Futures and cross-venue comparisons.
- **Validation:** chronological split, frozen hypotheses, untouched evaluation, multiple-testing controls, modeled costs and latency, WAIT benchmark, separate portfolio cash and risk constraints.
- **Horizons:** seconds through months, independent hypotheses and outcome windows. Cross-market relationships and possible market-structure shifts are research questions, not established results.
- **Gate:** no live trading qualification; independent QA and edge validation required before model promotion.

## 7. Public report verification

Run `python verify_public_report.py` for nine checks of the published aggregates, including block accounting, ordered observations, cost arithmetic and synthetic outcomes. It does not reproduce the proprietary engine or raw data.

[Detailed methodology, results and limitations](REPORT-2026-12-23.md) · [Previous research guide](https://github.com/numfect/research-notes/blob/847c054376a5d981a124ea3b4c9232e2e9bf639c/README.md)

Research documentation, not investment advice. Private source code, configuration, logs and credentials are not published.
