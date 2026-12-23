# NUMFECT × RAVEXIS

**English** · [Polski](README.pl.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-br.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-cn.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Kiswahili](README.sw.md) · [isiZulu](README.zu.md)

![NUMFECT / RAVEXIS — research, PAPER and LAB](research-20261223-cover.svg)

**No position is a position.**

NUMFECT is a developing research environment for recording markets, testing decisions and settling simulations. RAVEXIS is the research layer designed to learn from historical and new observations. This is not a signal service, live-trading product, or promise of returns.

[**Research and test report · 23 December 2026**](REPORT-2026-12-23.md) · [Chart gallery](CHARTS.md) · [Report data](research-evidence-20261223.json) · [Archived research guide](https://github.com/numfect/research-notes/blob/847c054376a5d981a124ea3b4c9232e2e9bf639c/README.md)

## 01 / Data: building a market library

![Collection: 2,045,973 candle records; 2,206 of 4,446 blocks processed](research-20261223-collection-en.svg)

*Snapshot, 23 Dec, 16:51 CET. 49.6% is the share of blocks processed, not the share of all possible candles. Collection is incomplete.*

The first stage covers 494 active Spot pairs and one-year hourly windows. Futures, additional venues and longer histories are planned. Missing data, market listings and the actual available coverage must remain explicit.

## 02 / Evidence: what has actually been tested

![427/427 selected offline tests, 46/46 timely hourly observations, 18/18 PAPER decisions settled, zero exchange orders](research-20261223-evidence-en.svg)

| Test | Result | What it establishes |
|---|---:|---|
| Selected offline LAB tests, 23 Dec | 427/427 | Developer rerun, including data-window validation, journaling and settlement. |
| Controlled hourly data-collection trial | 46/46 eligible hours | All timely, p95 15.2 s; snapshot restoration passed. |
| Separate BTC PAPER stream | 18/18 settled | 161 candles in the report, zero pending decisions. |
| Exchange orders in these runs | 0 | Research-only operation, no real orders. |

These are separate measurements, not one end-to-end certification. Independent technical review and qualification of a trading edge remain open.

## 03 / Research: costs matter, including negative results

![2026 BTC historical replay after modeled costs: +1.84/+0.34 PLN and -2.63/-4.53 PLN; WAIT 0](research-20261223-replay-en.svg)

On 7,944 hourly historical BTC observations in 2026, a price-only variant returned a hypothetical +1.84 PLN under base modeled costs, shrinking to +0.34 PLN under stressed costs. A price-plus-calendar variant was negative. WAIT = 0 PLN.

These are sums of independent hypothetical 50 PLN positions, without leverage or compounding; not portfolio performance, an account balance or real trades. **Edge not confirmed.** The data have been used in development and do not constitute a final untouched independent evaluation.

## 04 / Where we are going

![RAVEXIS research roadmap: seconds to months](research-20261223-horizons-en.svg)

1. **Data:** validated Spot history → Futures → additional venues, with comparable timestamps, instruments, costs and coverage.
2. **Cross-market research:** relationships between crypto, FX, indices and selected macro variables. Look for repeatable anomalies rather than assume an edge.
3. **RAVEXIS / ASSET:** separate short- and long-horizon hypotheses, explicit validity windows and later outcomes; learning on verified batches and independent qualification.
4. **Quality:** chronological splits, costs, stress, WAIT comparison and protection against future-data leakage. No live deployment or trading before separate qualification.

*This is a research roadmap, not a list of deployed features. Collecting data does not establish autonomous model training or profitability.*

## 05 / Explore

- [Technical report – evidence, limits and measurements](REPORT-2026-12-23.md)
- [Current and educational chart gallery](CHARTS.md)
- [Research guide from 19 Dec – preserved in history](https://github.com/numfect/research-notes/blob/847c054376a5d981a124ea3b4c9232e2e9bf639c/README.md)
- [NUMFECT on X](https://x.com/NUMFECT)

Documentation-only repository. Engine code, decision parameters, account settings, credentials and private files are not published. Educational research, not investment advice.
