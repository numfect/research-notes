# NUMFECT / RAVEXIS — anatomy of a decision

**English** · [Polski](README.pl.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-br.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-cn.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Kiswahili](README.sw.md) · [isiZulu](README.zu.md)

**Research dossier 001 | evidence as of 23 December 2026 | LAB / PAPER**

[Polski](README.pl.md) · [Measurement and test register](REPORT-2026-12-23.md) · [Figures F01–F04](CHARTS.md) · [Public aggregates](research-evidence-20261223.json)

**Reading time: approximately 30–40 minutes, including the exercises.** Each puzzle explicitly uses fictional data. Historical replay results are distinguished from technical measurements and from future plans. This publication contains no proprietary execution code, credentials, private settings, investment signals, or promises of profitability.

## Contents

1. [What we are trying to build](#1-what-we-are-trying-to-build)
2. [Starting without the answer](#2-starting-without-the-answer)
3. [The first examination: three possible futures](#3-the-first-examination-three-possible-futures)
4. [From a correct trade to a correct system](#4-from-a-correct-trade-to-a-correct-system)
5. [The second card: memory that does not select winners](#5-the-second-card-memory-that-does-not-select-winners)
6. [From a market to a network of markets](#6-from-a-market-to-a-network-of-markets)
7. [Where we stand: measurements and unfinished work](#7-where-we-stand-measurements-and-unfinished-work)
8. [What should happen next](#8-what-should-happen-next)
9. [Questions that cannot be left unanswered](#9-questions-that-cannot-be-left-unanswered)

---

## 1. What we are trying to build

An ordinary chart appears simple. You can see where a purchase would have worked, where a sale would have been worthwhile, and where sitting out would have been better. You can see large price moves and follow the line with your eyes. The difficulty begins when we turn the clock back. Suddenly the rest of the chart is unavailable. We do not know the next candle, the next public announcement, the price that could actually be executed, or whether the relationship between two assets will survive tomorrow. All we have is the information available at the time and a decision that must be justified without knowing its outcome.

That is the starting point for NUMFECT. We are not building another indicator that paints the past. We want an environment in which a decision under uncertainty can be examined, its context reconstructed, its consequences accounted for, and the claim that a system learned something tested. RAVEXIS is the research layer we intend to develop using a growing library of data and decision memory. NUMFECT maintains observations, checks their quality, runs simulations and reports evidence. Building the infrastructure for learning is not proof that a complete model is autonomously training or trading profitably.

### Project assumptions

| Area | Assumption | What we do not take for granted |
|---|---|---|
| Observation | Markets are dynamic and interconnected | A stable correlation or an advantage merely because two charts look similar |
| Time | A decision can use only information available beforehand | Later news, later candles, revised figures or an unattainable execution price |
| Decision | BUY, SELL and WAIT are alternative research hypotheses | An obligation to trade or a model that cannot be wrong |
| Memory | Failures, abstentions and alternative outcomes contain information | Selecting only the favorable cases after the result is known |
| Capital | An economic outcome requires costs, liquidity and cash constraints | Confusing a sum of hypothetical gains with a portfolio result |
| Risk | An independent qualification layer can reject a proposed action | Model confidence replacing documented limits |
| Learning | Training, validation and final evaluation remain distinct | Automatic improvement merely because the data count increased |
| Evidence | Each result has scope, version, assumptions and limitations | A green technical check implying profitability or live readiness |
| Development | Start with crypto; other markets can provide context | A requirement to trade every instrument observed |

In practical terms, the project can be understood as six areas of responsibility. They are not six separate autonomous people, and the description is not a claim that every function has already been implemented:

- **NUMFECT** maintains data flow, input/output contracts, work queues, reporting and the simulation environment.
- **RAVEXIS** is intended to study hypotheses, build candidates and compare them with subsequently observed history. A research system should be willing to test a simple rule as well as a more complex AI model.
- **HISTORIA** preserves the distinction between what was known before a decision and what was learned afterward. It should make successful outcomes, mistakes and refusals inspectable.
- **ASSET** is a multi-horizon concept for assessing an instrument. The same price change may mean something quite different over a minute, a week or half a year.
- **QUANT** is the quantitative simulation and accounting foundation. It addresses comparability of costs, funds, execution and portfolio outcomes. In LAB, using a common pinned implementation is preferable to maintaining inconsistent profit counters.
- **Risk qualification and oversight** are separate from hypothesis generation. Market research, coordination and review can contribute opinions, but a positive opinion is not an independent test result.

The distinction matters because a system might identify a candidate anomaly before it can execute a trade. It might correctly simulate settlement without possessing an edge. It might also correctly determine that a decision cannot be assessed because data are missing. That is information, not something to hide. The absence of a position should not be an excuse for technical failure; it must be distinguishable from a deliberate decision to refrain from acting.

### Three reports with the same result

Imagine three reports ending with 0 PLN. In the first, the model had all required inputs and decided that the opportunity was insufficient after costs. In the second, a usable quote did not arrive and the simulation was blocked. In the third, a position was proposed but the execution model did not fill it. Putting them all under "WAIT" would mislead the learning process. We would not know whether to improve the decision rule, the quality of data, the model of execution or system reliability.

A useful record therefore stores not only an outcome but the reason for that outcome. A signal is a proposal, a decision applies constraints, and settlement is a separate event. Each requires a different type of evidence. A missing event cannot be repaired by having a report manufacture a favorable result after the fact. That premise shapes every stage that follows.

---

## 2. Starting without the answer

The project did not begin with a proven trading strategy. It began with the need to build a procedure that would honestly evaluate a strategy. First define the event being studied. Then define when a decision can be made and what outcome will evaluate it. Only then ask whether making the decision requires a sophisticated model. We do not want to use artificial intelligence as a way to hide questions that have not yet been answered.

The following chronology is a progression of research problems, not a fictional stopwatch beginning with the first line of code. The individual measurements are given only where there is preserved evidence. We deliberately avoid a single percentage claiming how complete an entire product has become.

| Stage | Principal problem | What was obtained | What remained unresolved |
|---|---|---|---|
| 1. Individual experiment | Can we reconstruct entry, exit and costs? | Controlled PAPER cycles and refusal to act in an unsupported case | Durability, shared capital and data quality |
| 2. Ledger and reservation | Can two operations spend the same funds? | Available cash separated from reserves; tests of purchases including costs | Integration of all paths and independent qualification |
| 3. Decision time | Is the model using a price it could not have known? | Separation of observation, decision, possible execution and future outcome | Real latency, quotes and market scale |
| 4. Durability | What happens when a process is interrupted and retried? | Selected retry, failure, migration and restoration tests | Full review of all paths, including external services |
| 5. Learning candidates | Can outcomes and alternatives be recorded and compared? | Queue, candidate evaluation, immutable hypothesis and later settlement in LAB | Sustained actual training on complete history |
| 6. Shared quantitative engine | Do comparisons use consistent currency, capital and costs? | RAVEXIS/QUANT integration trial, funds constraints and rejection accounting | Actual costs, harmonized intervals and independent acceptance |
| 7. Multi-pair library | Is the data set broad and does it preserve gaps honestly? | More than two million saved candle records and a plan covering 494 active Spot pairs | Completion, coverage audit and additional markets |
| 8. Hypothesis qualification | Does an advantage survive costs and periods not used for selection? | Early historical comparisons with both small positive and negative outcomes | NOT CONFIRMED; independent testing needed |

The first experiments concentrated on correctness of simulation. That may sound modest. Why start by finding out whether a system subtracts a fee and records a transaction once when the longer-term ambition is a research model? Because an incorrect ledger makes every subsequent result suspect. Even the best forecasting model cannot repair corrupt execution accounting.

Another lesson was that a more sophisticated model does not necessarily mean a better process. A system should be able to begin with a simple candidate using price information, for example, and only then add calendar, trade flow or another market. Complexity itself is not a reward. When an extra variable fails to improve the result outside the development sample, its value as additional information is not established. A feature that raises the win rate while increasing the total loss is not automatically an improvement, either.

As experiments accumulated, the questions evolved. Instead of asking "Can the simulator buy?", we started asking "Can it refuse a purchase when it has insufficient evidence or cash?" Instead of asking whether it found a signal, we wanted to know whether a reviewer could reconstruct why it accepted or rejected the signal. Instead of asking whether the process ran after a restart, we asked whether repeating the same operation preserves the correct state without manufacturing an extra result.

### Increasing test scope, not percentage completion

The selected LAB suite expanded alongside the work. An earlier isolated developer acceptance run passed 419/419 tests against a manifest of 123 files. After the addition of controls addressing a real data-window problem, the selected suite grew to 427/427. A repeated developer run on 23 December took 30.577 seconds. These numbers are not a percentage of code coverage, certification of the entire product, or independent QA. They mean precisely that the selected tests passed in the corresponding test environment.

There was also a distinct synthetic evaluation of learning workload. Twenty-one series with 365 days of hourly records provided 183,960 candles; twenty studied pairs with three model candidates yielded sixty fits. The isolated LAB measurement was 54.569 seconds on one logical CPU and approximately 76 MiB peak memory. That is a useful resource-planning observation, not a promise of the same performance on a phone, a server or the entire market. The workload and environment matter as much as the final numbers.

### Selected dated milestones

| Period (2026) | Earlier state → measured step |
|---|---|
| By 19 December | Individual PAPER cycles → cash reservations, duplicate-settlement controls and the next-available-price test. |
| 20 December | Historical comparisons → initial controlled demo-environment reads; no real orders. |
| 21–23 December | Separate hourly collection trial → 46/46 eligible hours on time and verified snapshot restoration. |
| 22 December, 23:26 CET | Multi-pair collection: 1,183,503 saved candle records and 1,273/4,446 processed blocks. |
| 23 December, 04:15 CET | Selected LAB acceptance: 419/419 tests and 123/123 files in the manifest. |
| 23 December, 16:51:44 CET | Collection of 2,045,973 candle records and 2,206/4,446 blocks; incomplete. |
| 23 December, developer LAB rerun | 427/427, 30.577 s; independent qualification still open. |

The observed change between the stated collection snapshots was **862,470 records** and **933 processed blocks**. That is a difference between two measured states, not a continuous collection rate or a finish-time forecast.

---

## 3. The first examination: three possible futures

A real market has no rewind button. Once we enter a position, we learn the result of that action. We cannot simultaneously buy, sell and remain out under exactly the same conditions without affecting the portfolio. Research can construct alternative scenarios under common assumptions. This is the first interesting feature of our approach: a memory of the consequences of decisions, not merely a memory of prices.

For each candidate, identify beforehand the information available to the decision, the possible alternatives, the time horizon and the conditions for settlement. Later data must not rewrite the initial record. If the system had only price and volume at the time, we cannot later add that it knew a public announcement released afterward. A counterfactual SELL result does not become an historical transaction. It remains a modeled alternative under a specified instrument and execution assumption.

### Puzzle I — a gain that never existed

Consider a fictional example. An instrument is priced at 100. The opening price of the next candle, which is the defined reference for possible execution in this example, is 101. At the end of the evaluation interval the price is 102. The model had seen 100 and selected BUY. One analyst says: "We predicted a 2% increase." Another calculates a smaller hypothetical outcome.

1. Is the value 100 necessarily an execution price for a decision made after the first candle closed?
2. Does 102−100 demonstrate an edge if 101 was only available later?
3. What role does WAIT have in the comparison?
4. What do we do if the next opening price is missing?

<details>
<summary>Answer — open after considering your own</summary>

The model cannot be credited with a move before the earliest modeled executable price. If entry is 101, the change to 102 is approximately 0.9901%, not 2%. Costs reduce the result further; actual executability has not been established here. WAIT is a separate no-entry scenario and equals zero in this simplified model. A missing next open prevents a fully specified settlement or triggers a block under the applicable contract. It cannot grant permission to borrow a later price.

</details>

### What this means for learning

A label that says BUY was a success loses information about whether that decision was better than the alternatives. Preserving its context and the alternative outcomes is more informative. An alternative is nevertheless a model, not reality: a short sale may be unavailable in the relevant Spot instrument. Before comparing BUY and SELL, distinguish the directional price movement from a hypothetical position and from an actual accessible instrument subject to its own costs. Mixing those categories creates unsupported conclusions.

In synthetic tests we examined, among other cases, a hypothetical position with a PLN 50 notional. With a move from 100 to 101 and a modeled total cost of ten basis points, the result is +0.45 PLN; at twenty basis points, +0.40 PLN. For a move from 100 to 99 the results are −0.55 and −0.60 PLN, respectively. WAIT is zero. This family of tests demonstrates arithmetic and the separation of decision from outcome. It does not show that the model predicted the move.

| Synthetic scenario | Cost 10 bps | Cost 20 bps |
|---|---:|---:|
| BUY 100→101 | +0.45 PLN | +0.40 PLN |
| BUY 100→99 | −0.55 PLN | −0.60 PLN |
| WAIT | 0.00 PLN | 0.00 PLN |

Learning from these records changes the question. Rather than ask "How often was I right?", ask what information was available, what alternatives existed, how the modeled costs altered the result and which questions could not be resolved. After a series of cases we can investigate which similarities add information. It is easy to construct a memory of successful examples only. It is harder to build the memory so that a reviewer a month later can understand why the system thought a relationship deserved more investigation and why it rejected another.

---

## 4. From a correct trade to a correct system

### Puzzle II — two sound purchases, but only one can fit

Assume 100 PLN of capital and two distinct signals, each requesting a 50 PLN position. Both signals appear plausible. Each position incurs a positive cost, however. An analyst examines the first proposed purchase independently and concludes that it fits. A second analyst does the same for the second purchase. Can the portfolio carry out both?

Here is the trap. If we count nominal positions only, the two purchases fit exactly. After adding costs, they do not. If the modules both observe the same initial state and independently spend the same funds, the simulator may fabricate an execution and a negative cash balance. Even if both markets subsequently rise, the claimed portfolio return is invalid. The solution is not a more conservative price forecast. It is a coherent shared ledger, reservation and execution model.

In a controlled QUANT × RAVEXIS integration trial, we simulated 100 PLN of capital and two intentions of 50 PLN each. One completed and the other was rejected without charging an execution cost to the rejected attempt. Ending hypothetical value was 99.85 PLN. Cash did not become negative. This is evidence of a particular accounting behavior in one controlled scenario, not evidence that a candidate was profitable.

Why does this matter? It is possible to show a chart with one hundred hypothetical positions of equal notional and add their results. Such a number may help compare a set of independent alternatives. It is not a result earned by a common pool of capital. To claim a portfolio result, we need order, cash reserved at each point, currency and the status of every rejected entry. Only then does portfolio profit or loss become a comparable measure.

### Learning from failures

Consider a puzzle unrelated to market direction. A process received data, wrote a result and then stopped immediately. On restart it receives the same job. Was the job already settled? If recording the result and marking completion are inconsistent, the process might settle twice or silently skip work. This problem can be tested deliberately by interrupting the process before or after a durable write and checking what state is produced after recovery.

Selected controlled paths passed restoration and retry tests without an additional settlement. Incomplete database migration and corrupted inputs were studied separately. We do not extend those results to every external service. An external system might accept a request before our process receives confirmation. Correct internal deduplication is not a universal guarantee of exactly-once execution across external systems. Such a state requires its own reconciliation process and no blind retry.

The same logic appears when receiving market data. If a venue returns a page containing valid candle records outside the requested interval, it is not correct to assume that the entire response is useless, nor to accept it indiscriminately. The validator has to establish the structure and validity of those records, check duplicated timestamps, future timestamps and other constraints. Only valid records within the expected interval can be retained. Unresolved integrity issues must stop or label the affected data, not fill a gap with an invented price.

During actual historical collection, earlier-than-requested candles and transient read failures were observed. A bounded data-window handling correction was tested offline. A separate single read of a problematic page subsequently returned 1,000 out of 1,000 valid records. Collection resumed at the pending checkpoint without restarting all previously completed work. This is a practical reason to make a checkpoint durable: a flawed response need not turn hours of work into a complete repeat. It does not imply that every future error can be recovered automatically.

---

## 5. The second card: memory that does not select winners

A common research trap is to choose the most convincing rule after looking at the results, then present the same data as evidence that the rule works. With hundreds of instruments, many features and multiple lag lengths, it is easy to discover something that appears unusual merely because enough possibilities were tried. We can reduce the problem by fixing hypotheses beforehand, separating selection and evaluation periods, accounting for multiple comparisons, including costs and studying different regimes. Those steps are not decorative methodology. They are needed for interpreting the number.

Our approach aims to support a memory of candidates, including the losers. RAVEXIS should not simply collect the cases in which it was right about direction. It should be able to record that an additional source of information degraded results, that an effect disappeared with higher costs, or that a sample was too small to resolve the question. Negative evidence does not establish that the overall project has failed. It identifies conditions under which a particular hypothesis did not pass its test.

### Results rather than declarations

In one historical BTC Spot replay from 2026, we compared a price-only variant with a variant that added calendar information. The evaluation sample included 7,944 observations and used a one-hour horizon. Every hypothetical entry had an equal PLN 50 notional without leverage or compounding. The comparison used modeled round-trip costs of ten and twenty basis points. The resulting amounts are sums of independent equal-notional hypothetical positions, not an account balance or the equity curve of a shared portfolio. They do not model every condition of actual execution, foreign-exchange conversion, financing or taxation.

| Variant | Entries | Gross result | 10 bps costs | Net 10 bps | Net 20 bps |
|---|---:|---:|---:|---:|---:|
| Price | 30 | +3.34 PLN | 1.50 PLN | +1.84 PLN | +0.34 PLN |
| Price + calendar | 38 | −0.73 PLN | 1.90 PLN | −2.63 PLN | −4.53 PLN |
| WAIT | 0 | 0.00 PLN | 0.00 PLN | 0.00 PLN | 0.00 PLN |

![F03. Sensitivity of hypothetical results to modeled costs](analysis-20261223-cost-en.png)

The instructive point is that the simple story "more information = a better decision" does not explain the result. In this sample the calendar context did not improve the outcome; its variant was negative before costs. The price-only variant retains a small positive hypothetical total under higher costs, but the fall from +1.84 to +0.34 PLN illustrates the importance of the cost model. We do not conclude that there is a confirmed trading edge. The data had been used for development and were not an untouched independent final evaluation. It would be inappropriate to extrapolate from this result to a monthly profit or a larger amount of capital.

Two separate families of development replays with a two-hour horizon also produced negative results. In the 2026 sample of 993 evaluation cases, three context variants yielded 121, 8 and 153 hypothetical entries. At the more stringent modeled cost, the outcomes were −23.99, −3.09 and −23.04 PLN. A separate 2025 sample contained 406 evaluation cases; the trade-flow, price and combined variants were all negative after modeled costs. Comparing the two periods as if they were controlled variations on exactly the same observations would be misleading. The detailed values are available in the current [measurement register](REPORT-2026-12-23.md).

![F04. Negative outcomes in two separate two-hour development samples](analysis-20261223-context-en.png)

### Puzzle III — does a higher win rate mean a better model?

Fictional method A has an 80% win rate. Of ten entries, eight return +1 PLN and two return −5 PLN. Method B wins only four times out of ten. Each win returns +4 PLN, each loss −2 PLN. Which looks the more impressive when we show nothing but the win rate? Which has the better total in this specific example before costs? What changes if the total cost per position is 0.25 PLN and certain intended entries cannot be executed?

<details>
<summary>Answer</summary>

A: 8×1−2×5 = −2 PLN before costs. B: 4×4−6×2 = +4 PLN before costs. After ten costs of 0.25 PLN, A = −4.50 PLN and B = +1.50 PLN, assuming all ten positions were executable under the model. Neither example predicts the future. Different losses and their chronological order can also lead to different drawdowns. A win rate is not a sufficient measure of economic performance or risk. Non-executable entries require a separate state and cannot be replaced with conveniently selected fictional fills.

</details>

Even if B beats A and WAIT in a development sample, B does not automatically receive the status of winner. A new period, predeclared conditions and a model of execution are needed for a stronger conclusion. If we observe a result and then adjust the entry rule, holding interval and selection conditions, this test is no longer new. There is a legitimate place for those improvements: they return to the training or development step and call for another independent evaluation.

---

## 6. From a market to a network of markets

Assume two assets are highly correlated. They tend to move in the same direction, and when the first chart rises sharply the second chart looks almost identical. It is tempting to think that watching the first and trading the second is sufficient. Similar charts are not sufficient. Both assets may have received the same information. One venue might record a trade earlier because it has greater liquidity. The second observation may arrive later simply because the data transmission is slower. The two markets could be open in different sessions, or one instrument could be quoted in another currency.

We are therefore not looking for correlation alone. We are interested in a potential **disproportionality**: is the present response different from the response usually observed under comparable conditions? Does a relationship repeat when the magnitude of the move changes, in another period and under a different volatility regime? Is there a detectable moment when information is available from A and B has not yet responded? Does A add anything beyond what can be inferred from B alone? Most importantly, does economic value remain after delay, costs and execution limitations?

There is no need to assume that B always follows A. B may usually react at nearly the same moment but appear delayed when turnover is low. It may react more strongly during a crisis than in normal conditions. It may display an effect only on one side of a move. Those cases offer hypotheses, not entry instructions. Their comparison requires ordered events, conditions known at the time and subsequent outcomes under comparable assumptions.

### Scope of market research

| Area | Example research question | Priority |
|---|---|---|
| Crypto Spot | Does liquidity or a relationship with BTC alter the reactions of other assets? | Current collection and PAPER |
| Crypto Futures | When do contract prices differ from Spot, and what roles do funding and open interest play? | Next planned separate data set |
| Other crypto venues | Are price and timing differences repeatable, rather than driven by clocks and network delays? | After source and coverage qualification |
| Foreign exchange | Do dollar moves, shared shocks and market sessions help explain the crypto context? | Planned comparative research only |
| Indices, gold, bonds and selected macro variables | Does a shift in risk appetite, cost of capital or macro conditions help explain a regime change? | Planned observation only |
| Other observable niches | Do well-defined disproportionalities and falsifiable explanations exist? | Separate research after data qualification |

The first area is in active collection. The other areas are directions for development. We do not claim integrations with venues whose access, coverage and limitations have not been verified. This is not a plan to trade every market we observe. Information from another asset class might help assess the crypto context without opening a position in that asset class at all.

There are reasons to examine this broader context. Research by the [IMF on the crypto cycle and US monetary policy](https://www.imf.org/en/Publications/WP/Issues/2023/08/04/The-Crypto-Cycle-and-US-Monetary-Policy-534834) and [spillovers between crypto assets and financial markets](https://www.imf.org/en/Publications/WP/Issues/2023/09/30/New-Evidence-on-Spillovers-Between-Crypto-Assets-and-Financial-Markets-539476) motivates the study of these relationships. It does not establish that NUMFECT has discovered a new edge or that such relationships always hold under the same conditions. It does suggest that treating crypto markets as completely separate from the rest of the financial world is an oversimplification.

### Puzzle IV — three clocks, two markets, one illusion

A thought experiment: Market A trades throughout the weekend, while Market B is closed. Important economic news appears on Saturday at 11:00. A falls 4%. B opens on Monday 3% below its Friday close. From its first accessible price on Monday it then rises 1%. Can a hypothetical trader who observed the fall in A and opened a short position only at B's Monday opening claim the 3% opening gap as their gain?

<details>
<summary>Answer</summary>

No, if the gap occurred before the first accessible execution price. Distinguish the time of the event, the time at which its information was available, and the first possible execution time. Different trading calendars can fabricate an apparent lead on a chart. In this artificial case the movement after B opened was actually contrary to the proposed short. We can investigate whether A reveals anything that remains to be priced after B opens, but cannot attribute the closed-market move to a position entered on Monday. Neither correlation nor a visually earlier response identifies a causal relationship by itself.

</details>

### A horizon of seconds and a horizon of six months are different questions

A great deal can be examined over an hourly interval, but not everything. An hourly candle aggregates the movements within the hour. It does not tell us whether a five-second effect existed and vanished before the first usable quote. To investigate those questions, we require separate trade or quote observations, exchange event time, and the time when the observations actually reached the system. Technical experiments have tested the distinction between network receipt delays and a delayed market reaction. They do not establish an ability to capture profitable trades over seconds.

Long horizons pose different challenges. Economic information may affect market conditions gradually, influence decisions across periods and have repercussions in different instruments. We cannot repeatedly apply a next-minute forecast and call the result a six-month forecast. For a long-horizon hypothesis we need different context, separate validity windows and a distinct definition of outcomes. Over a longer period there are more competing explanations and more opportunity for conditions to change.

This is the motivation for ASSET. An instrument assessment should preserve separate hypotheses for short, medium and long horizons. A short-term candidate may indicate a decline while a longer-term hypothesis remains positive. That is not necessarily a contradiction. A system should not silently average those directions. It needs to know the period to which each estimate applies, the conditions under which it is useful, what could invalidate the claim, and when a result becomes assessable. A longer-horizon judgment cannot be declared wrong just because the next hour moves the other way. Nor is it legitimate to keep moving the expected evaluation date indefinitely to preserve a previous forecast.

| Horizon | Research question | Independent requirement |
|---|---|---|
| Seconds – minutes | Quote differences, delays, market microstructure | Event-based observations, liquidity and measured latency |
| Hours – days | Relative movement, information response, short regime changes | Consistent timestamps and comparison after costs |
| Weeks – months | Macro relationships, cycles, relative valuation across environments | Defined long window, no future revisions, independent validation |

A future study of market automation and AI requires similar discipline. Algorithmic trading existed before popular generative models. We do not identify a single date on which the entire market suddenly behaved differently. Possible hypotheses involve response speed, the lifespan of discrepancies, stability of cross-asset correlations and participant behavior. Before attributing a change to AI adoption, other simultaneous causes must be considered: infrastructure, regulation, liquidity, institutional composition and economic conditions. This is an open research direction, not a confirmed anomaly.

---

## 7. Where we stand: measurements and unfinished work

As of 23 December 2026 there are separate evidence streams. The following values are snapshots or results of defined trials, not a combined completion percentage for the entire project.

### 7.1. Actual market history

At 16:51:44 CET, collection had saved 2,045,973 closed hourly Spot candle records. The plan covered 494 active pairs and 4,446 request blocks for a one-year window. The theoretical maximum for 365 complete days of all pairs is 4,327,440 records. It is not an expected actual denominator: certain pairs have shorter listing histories, missing data may occur, and historically delisted pairs require separate treatment.

![F01. Observed collection checkpoints and block status](analysis-20261223-collection-en.png)

| Snapshot category | Count |
|---|---:|
| Complete blocks | 2,090 |
| Partial blocks | 34 |
| No-data blocks | 82 |
| Pending | 2,240 |
| Total processed | 2,206 / 4,446 (49.62%) |

The processed-block percentage includes partial and no-data results. It therefore is not the percentage of historical candles that are complete. The upper chart contains observations at logged times, joined for readability. It is neither a continuous second-by-second measurement nor a forecast of the finish time. After this snapshot the collection process again required a one-off check of a response; a valid page was returned. We do not report the final number of candles or claim completion without evidence of final acceptance.

### 7.2. Separate infrastructure trial

A controlled hourly collection trial evaluated 46 eligible hours. All 46 were acquired on time, with no gaps in the qualifying interval. Measured p95 delay was 15.202 seconds against the trial protocol threshold of p95 ≤ 60 seconds. The final snapshot contained 141 closed hourly candles including initial context. Snapshot integrity and report reconstruction passed. The trial did not perform a controlled server restart, and we do not assign that test a result it never produced.

![F02. Observed p95 compared with the protocol limit](analysis-20261223-latency-en.png)

These measurements describe the ability to collect and preserve information in a specific trial environment. They do not establish the speed of actual order execution, the amount of capital earned or the accuracy of the next directional prediction.

In a separate BTC PAPER stream, the report at 17:11 CET contained 162 candles, 18 decisions, 18 settled and zero pending. Zero exchange orders were recorded and the model was not promoted. This is a later observation than the frozen 161-candle snapshot at 16:07 CET in the technical report. The two snapshots should not be combined or added. Settlement of eighteen decisions is not eighteen correct forecasts, eighteen real trades, or proof of a profit.

### 7.3. Evidence register

| Evidence | Result | Next condition |
|---|---:|---|
| Selected offline LAB suite | 427/427, developer rerun | Independent source and test acceptance |
| Public aggregate consistency checks | 9/9 | Publication arithmetic, not independent engine audit |
| Observation universe | 494 Spot pairs, year window, collection ongoing | Coverage and integrity audit, explicit gaps |
| Collection timing trial | 46/46 hours, p95 15.202 s | Longer trial and failure/recovery tests |
| Separate PAPER stream | 18/18 settlements, zero orders | Actual learning and cost qualification separately |
| Historical net outcome | Positive and negative hypothetical variants | Prospective validation; edge NOT CONFIRMED |
| Real trading | Not qualified | Execution gate remains BLOCK |

The published aggregates are accompanied by a small program for checking their internal consistency. A reader can run `python verify_public_report.py` without external dependencies to check the queue partition, chronological snapshots, cost arithmetic, synthetic outcomes and other declared relationships. We do not publish the proprietary engine, full data set or confidential artifacts. The verifier is a way to inspect the public presentation, not an undertaking that the entire internal experiment can be independently reproduced from this repository.

---

## 8. What should happen next

The next stage has to reconcile two aims. We do not want to wait for a perfect library of every conceivable market before investigating anything. We also do not want to train on incomplete or incorrect information because the data count happens to be large. The architectural direction is to accept separate, validated batches of history. An accepted fragment should be usable for bounded research with its origin, coverage and availability recorded. Collection can continue under its own lifecycle rather than becoming inseparable from estimation or evaluation. This is a development goal, not evidence that the operational product already learns autonomously around the clock.

### Research stage gates

| Next stage | Measurable acceptance condition | What stays blocked |
|---|---|---|
| Finish Spot history | Final state for every block, explicit gaps, coverage audit and verifiable archive | Model promotion on data not accepted |
| Learning from isolated batches | Each accepted batch has an identity, source, time coverage and reproducible result | Rewriting a historical outcome after evaluation |
| Futures and other crypto venues | Separate catalogs, common units and compatible timestamps; explicit accessibility of supplementary data | Treating Spot prices and contracts as a single market series |
| Multi-horizon evaluation | Separate hypotheses, costs and outcome windows; out-of-sample testing appropriate to each horizon | Extrapolating second-scale behavior to long horizons |
| Independent qualification | A separate reviewer reproduces pinned tests, checks data and reports failures with evidence | Automatic promotion |
| PAPER/DEMO | Qualified decision-to-execution-to-settlement cycle, constraints and interruption tests | LIVE orders without separate authorization and conditions |

The order matters, but we are not adopting an artificial deadline for completing the research. Source scope depends on measured throughput, data quality, secure storage and conditions of data use. We intend to extend hourly history to several years where it is available; for long-established instruments a longer history may be informative. Historically delisted instruments need attention as well. If we choose only today's active pairs and look back five years, the resulting sample may contain survivors rather than the universe that existed at that time. A large survivor-only data set is not a complete reconstruction of the earlier market.

The planned Futures data set is another example of why source contracts matter. Contract transaction prices, mark price, reference index, funding, open interest and any available liquidation information have to remain defined and separate from Spot. A venue may not provide complete multi-year history for each category. A working endpoint for candles cannot establish the availability of these additional observations. Gaps need to remain visible from acquisition through evaluation and reporting.

### What would successful model qualification mean?

Not a single positive P&L number. A convincing outcome requires a consistent body of evidence. First, the candidate should demonstrate that the information used for learning does not expose future outcomes to the decision. It must then be compared with a simpler model and WAIT using the same available evaluation interval. A later independent test needs to withstand realistically worse cost assumptions, changing market conditions and restrictions on data availability. The outcome should not depend entirely on one exceptional day. Finally, when multiple instruments are considered concurrently, the portfolio simulation must apply a common ledger for cash, reserves and modeled costs rather than sum independently optimized imaginary trades.

An honest protocol may conclude, "No edge was confirmed." That is a valid research result, not a documentation failure. If an extra information source does not help in independent testing, retain that answer together with the conditions under which it was obtained. Another experiment might investigate a different period or explanation. Repeatedly testing the same version on the same data is not automatically new knowledge.

A future user may want an interface that accepts a natural-language request to collect observations, learn or run a specific experiment. Such a feature should translate the request into explicit, testable conditions: source, interval, resource limit, comparison and completion criterion. Writing a request is not proof of a valid strategy or a basis for independently placing orders. This is a product direction, not a currently qualified operational feature.

---

## 9. Questions that cannot be left unanswered

During the project, the answer to one apparently simple question often depended on a different question we had not originally recorded. We value that more than a dramatic claim to have discovered a market secret. We are not claiming that other researchers have never considered these problems. Our ambition is to join the problems in one coherent research process, from information to decision to outcome and analysis of mistakes. A coherent process can be tested, improved and its earlier conclusions overturned.

Here are nine questions we want to be able to put to every candidate. A reader can use them to evaluate a different research system or simulation without accepting our assumptions on faith.

1. **When?** What is the earliest time that information became available, and what is the earliest possible time of execution? The distinction can overturn a seemingly clear lead on a chart.
2. **What was actually measured?** Was the displayed price a trade, a quote, a reference value, or a historical edition read later? Are two instruments comparable economic exposures?
3. **Compared with what?** Does the complicated method outperform WAIT or a simpler rule over the same period, with comparable information and costs?
4. **How many trials?** Does the report include every evaluated hypothesis, or only the winner? Are cases genuinely distinct, or did many of them arise from the same news event?
5. **What remains after costs?** What happens under higher fees, delayed execution, worse liquidity or a rejected entry? Were the costs counted once and in the right currency?
6. **Who carries the risk?** Is the report adding independent hypothetical positions, or modeling a single portfolio? Could the entries have been supported by the same capital?
7. **What about failures?** Can missing data, restart and retry create a duplicated outcome, change a prior decision or introduce a fictional settlement?
8. **Does the effect persist?** Does it survive a new period and different conditions with the rule unchanged? If the effect disappears, can the system abandon the candidate?
9. **What should intelligence do when it does not know?** Can it explicitly indicate insufficient data, an unresolved hypothesis or WAIT? Can it distinguish its uncertainty from a technical block or missing permissions?

### Final puzzle — one thousand opportunities

Imagine that a cross-market data set allows us to construct a thousand possible rules. Testing all of them on the same history yields ten positive outcomes. Five look particularly impressive. WAIT yields zero. The team presents only the five best variants and intends to promote them directly into a new portfolio. Which crucial piece of evidence is missing?

<details>
<summary>Answer and next experiment</summary>

The effect of selection across a thousand trials is unknown. The five impressive results may be random favorable deviations selected using the same data now presented as proof. Treat them as candidates, freeze them, and define an independent test before inspecting its outcomes. The evaluation should include the multiplicity of tested hypotheses, costs, accessibility, WAIT and simple alternatives, together with a coherent portfolio ledger. If all five fail the assessment, we cannot revisit that same period and change the criteria to preserve their winning status.

</details>

The most promising element of such a research system is not the possession of a secret fact. It is the ability to design an experiment that can demonstrate a mistake and retain that finding so that later trials can learn from it. That is the standard we want for RAVEXIS. This dossier has described the rationale and technical scope, measured progress, hypothetical results and the questions we have not resolved. It should be possible to distinguish a project under development from a product claiming a verified edge. Only preserved evidence and completed qualification criteria can change that status.

**Current status: LAB / PAPER. Data collection: ongoing. Selected tests: 427/427. Independent qualification: pending. Edge: not confirmed. Real trading: BLOCK.**

### Method and sources

- [Current measurement and test register](REPORT-2026-12-23.md)
- [Figures F01–F04](CHARTS.md) and [published aggregate data](research-evidence-20261223.json)
- [Public aggregate verifier](verify_public_report.py) — nine checks of the reported values, not the execution engine.
- [IMF: The Crypto Cycle and US Monetary Policy](https://www.imf.org/en/Publications/WP/Issues/2023/08/04/The-Crypto-Cycle-and-US-Monetary-Policy-534834)
- [IMF: New Evidence on Spillovers Between Crypto Assets and Financial Markets](https://www.imf.org/en/Publications/WP/Issues/2023/09/30/New-Evidence-on-Spillovers-Between-Crypto-Assets-and-Financial-Markets-539476)
- [Bailey et al.: The Probability of Backtest Overfitting](https://scholarworks.wmich.edu/math_pubs/42/)

This is a research project publication, not investment advice or a signal service. Proprietary execution code, decision parameters, account settings, credentials and confidential raw artifacts are not published.
