# NUMFECT | Charts and evidence

**English** · [Polski](CHARTS.pl.md) · [Project home](README.md) · [Report](REPORT-2026-12-23.md)

## Evidence and roadmap · 23 December 2026

![Historical collection progress](research-20261223-collection-en.svg)
![Technical evidence](research-20261223-evidence-en.svg)
![Exploratory historical replay — hypothetical results](research-20261223-replay-en.svg)
![Research roadmap — horizons](research-20261223-horizons-en.svg)

First two: measured collection and technical tests. Third: hypothetical results on historical data, not real performance. Fourth: planned research, not deployed. [Method and limitations](REPORT-2026-12-23.md).

## Educational guide — six fictional examples

The retained illustrations below explain how to interpret a test, not actual portfolio performance.

## 1. Which market moved first?

![Same news at 09:00. A trades first, but the first quote on B arrives at 09:10 at 108. B later moves to 109.](chart-01-market-timing-en.png)

Market A can appear to lead market B simply because B is closed. In this example, 108 is the first usable quote for B. Only the move from 108 to 109 is left afterward, before considering the bid–ask spread or fees. The chart does not establish that A predicted B.

## 2. Strategy versus cash and buy and hold

![From the same PLN 1,000 start, the strategy finishes at PLN 1,018, buy and hold at PLN 1,031, and cash at PLN 1,000.](chart-02-benchmarks-en.png)

All three comparisons use the same starting capital and time window. The two invested paths include their modeled costs. The strategy beats cash by PLN 18 but finishes PLN 13 behind buy and hold. It also fell from PLN 1,024 to PLN 970 along the way: a PLN 54 drawdown from that peak, about 5.3%. The final value alone tells only part of the story. Cash here is a flat reference with no interest.

## 3. Gains and losses by time of day

![Five fictional sessions and four example windows. The totals after costs are +13, −2, +20 and −4 PLN, a total of +27 PLN.](chart-03-time-heatmap-en.png)

Each cell is the net result for one session and time window. Blue marks a gain; tan marks a loss; neutral gray marks a result of zero. The best-looking window in five fictional sessions is not evidence that the same hours are consistently better. This chart has no live positions or real schedule information.

## 4. How costs change the result

![From PLN 48 before costs, subtract PLN 12 in fees and PLN 9 in spread and slippage to get PLN 27 after costs.](chart-04-cost-waterfall-en.png)

This is the same fictional five-session result as in the heatmap. Modeled costs consumed PLN 21, about 44% of the pre-cost result. We model spread and slippage once; if the amounts are already reflected in fill prices, they are not deducted again.

## 5. Why there was no trade

![Of 25 fictional cases without a position, 12 were deliberate passes, 6 had missing data, 4 were blocked, and 3 had orders that did not fill.](chart-05-no-trade-reasons-en.png)

Only 12 of these 25 cases were deliberate decisions to pass on the opportunity. The other cases are different: no reliable input, a technical block, or no fill after an attempt. A block can be correct behavior; these categories do not by themselves imply an error or a missed profit.

## 6. A high win rate can still lose money

![Eight gains of PLN 1 total +8 PLN. Two losses of PLN 5 total −10 PLN. Total before fees: −2 PLN.](chart-06-win-rate-en.png)

Eight wins out of ten is an 80% win rate. In this example the average loss is five times the average win, so the result is −2 PLN even before fees. Trade count, the size of wins and losses, and costs belong together.

[Back to the research guide](README.md) · [Wykresy po polsku](CHARTS.pl.md)
