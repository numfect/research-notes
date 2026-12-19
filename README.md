# NUMFECT | What has the market already priced in?

**English** · [Czytaj po polsku](README.pl.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-br.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [हिन्दी](README.hi.md) · [বাংলা](README.bn.md) · [Bahasa Indonesia](README.id.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh-cn.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Kiswahili](README.sw.md) · [isiZulu](README.zu.md)

**[Chart gallery: six illustrated examples](CHARTS.md)**

These language editions were selected for broad readership, with the G20 as inspiration. This is not an official G20 language list.

**No position is a position.**

NUMFECT is a prototype for testing decisions without risking real money. This public guide explains what we follow in crypto, FX and less-followed markets, what we count as evidence, and why we compare taking a position with staying out. All numerical examples below are fictional. This guide contains no source code, execution rules, or private test results.

**Reading time: about 30 minutes, including the examples and short exercises.**
### Contents

1. [What we are building and where we stand](#chapter-01)
2. [What we follow](#chapter-02)
3. [What was known when the decision was made](#chapter-03)
4. [Does one market lead another](#chapter-04)
5. [What is left after costs](#chapter-05)
6. [When staying out makes sense](#chapter-06)
7. [How we distinguish an interesting result from evidence](#chapter-07)
8. [Three public case studies](#chapter-08)
9. [What you will see in our reports](#chapter-09)
10. [Glossary and sources](#chapter-10)

<a name="chapter-01"></a>

## 1. What we are building and where we stand

![Illustration 1: What we are building and where we stand](figure-01-prototype.svg)

*Observe, test, then conclude. The checks are not a claim of profitability.*

Imagine opening a chart in the evening. You can see where the price fell, where it bounced, and where you “just had to buy.” That is a true description of the chart, but not of the decision. In the morning, you did not know what would happen next. By the time you saw the change, the market might already have priced in most of the information. The price on the screen might have looked better than the price you could actually buy at. And if you had entered, you would not have known for sure whether to wait or get out.

NUMFECT is meant to take us back to that moment. We want to see what information was available then, what decision it supported, what might have prevented execution, and what would have been left after costs. A user should be able to tell the difference between “the system spotted a possible opportunity,” “the simulator opened a position,” and “the position made money.” Those three statements are easy to confuse.

For now, we are starting with crypto in **paper trading**, meaning simulation with virtual money. The prototype completed a controlled cycle of buying, selling, and accounting for fees. In a separate test, it did not open positions in markets that version could not handle. These are different technical achievements: correct settlement and a correct refusal to trade. Neither establishes that the strategy is profitable. This guide does not offer live trading, publish signals, or promise returns.

### Development update · 19 December 2026

- **One budget across markets.** In an isolated simulation, once one operation reserved funds, a second operation could not spend those funds again. A read-only report separates available cash from reserved funds and shows the reservations by instrument.
- **No duplicate settlement after a restart.** In a separate test, we stopped the process just after a write. Retrying the same operation after restart did not create a second settlement.
- **Execution price and costs in backtests.** A synthetic test confirmed that a decision made at a candle's close used the next candle's opening price, not the earlier close. Another test rejected a purchase when its total cost exceeded available cash.

These are results from separate controlled tests, not evidence of profitability or readiness for live trading. The next step is to connect reservations with position opening in the simulator.

The eventual product should be useful even when a strategy fails. If the answer is “it looked good on the chart, but the rule loses after costs,” the test has still done its job. It let us drop an idea without losing real money. That is also why we do not want to measure progress solely by counting new indicators, automations, or trades.

We separate three things: an **observation** says what happened; a **test** checks an explanation; a **conclusion** says what the test actually resolved. A good story is no substitute for a test, and a technically successful test is no substitute for a trading edge. This notebook is about questions and standards of evidence. Execution logic, parameters, and proprietary research materials remain private.

<a name="chapter-02"></a>

## 2. What we follow

![Illustration 2: What we follow](figure-02-markets.svg)

*Four areas of observation; the symbols are not trading positions.*

| Area | What we want to understand | How we treat it today |
|---|---|---|
| Crypto | How moves unfold, how liquidity differs, and how much of a move is left after the initial reaction | The current focus of the paper-trading prototype |
| Foreign exchange (FX) | How trading sessions, shared information, and the reporting currency affect comparisons | A direction for future research |
| Energy | How weather, demand, and supply constraints affect electricity, natural gas, and oil prices | Observation and questions for future tests |
| Emissions, metals, freight, and water | What the different series measure and when they help explain another market | Observation; a reported value is not necessarily a tradeable price |

### Crypto: similar charts do not mean identical markets

When a major crypto asset moves, many others can react around the same time. We are not interested in how many lines look alike. We want to distinguish a shared move from one market genuinely getting ahead of another. A smaller asset can show a bigger percentage move while offering less liquidity. If a single small trade updated the last price, a chart might hint at an opportunity that a larger order could not capture.

We also look at **what currency the result is measured in**. An asset can gain in Polish zlotys while falling relative to the asset used to buy it. If the question is “what is my position worth in PLN now?”, the zloty valuation matters. If the question is “did this exchange leave me with more units of the currency I started with?”, the trading pair matters. The answers can differ and both be right.

### FX: a currency move or a change in conditions?

Two pairs can react similarly because they share a currency or because both markets received the same macroeconomic news. We want to distinguish that from an observation in the first market helping predict a later move in the second. That calls for matching time periods, a clear starting point, and a check of what was already known.

A reference rate can be useful for valuing a portfolio, but it is not the same as a bid or offer available when a decision was made. You cannot value a morning entry at a rate published later and pretend the system knew it beforehand. Our reports should distinguish an exchange rate used for accounting from the market data used to replay a decision. The National Bank of Poland explains its [exchange-rate publication schedule](https://nbp.pl/statystyka-i-sprawozdawczosc/kursy/informacja-o-terminach-publikacji-kursow-walut/).

### Energy: the physical world is in the price

Electricity prices for a particular delivery day can depend on expected demand, available generation, weather, and transmission capacity. That is not simply another candlestick to put next to a crypto chart. For day-ahead data, we separate the delivery day from the time the auction result was published. “What could the system know before the auction?” is not the same as “what weather actually occurred?” [ENTSO-E](https://www.entsoe.eu/network_codes/cacm/implementation/sdac/) provides more detail on European day-ahead market coupling.

For oil and natural gas, we distinguish a news shock from a confirmed supply constraint. One hypothesis is that a move is more likely to continue while the physical problem persists. There is also a reason that might not help: by the time the constraint is publicly confirmed, expectations about its scale may already be in the price. Both can be true. Comparing similar events is how we find out whether there is regularly any move left after confirmation.

### Less-followed markets: an index informs, but it does not place an order

A freight index can tell us about shipping costs in a particular segment. It is not a single price for every cargo and route. A water index describes a defined part of the market, not a universal price of water. A commodity contract, an index, and a listed product that provides exposure to the same commodity can have different prices and behave differently. A discrepancy is not automatically a bad data point. First, find out what each series measures.

If one series follows exchange sessions and another is updated weekly, carrying the last observation forward does not create new data. When the contract month changes, be clear whether you are comparing the same contract or a series joined under an explicit rule. These series can help us ask better questions. They cannot establish a profit on a position that was never replayed.

### How to read this map

It is a map of research interests, not a catalog of finished features. Being interested in a market does not mean we have data of sufficient quality, can place orders, or have found an edge. We check those separately. Sometimes a market is interesting precisely because it helps explain a move elsewhere, even if it is never the subject of a simulated trade.

<a name="chapter-03"></a>

## 3. What was known when the decision was made

![Illustration 3: What was known when the decision was made](figure-03-clock.svg)

*09:10 is the illustrative entry. The move to 108 happened before it.*

A single chart can hide several clocks. The first is when an event happened. The second is when the information became public. The third is when a quote became available that could actually be used. If a data source is delayed or revises figures after the first publication, we must also distinguish the version available at the time from the one visible later.

**Fictional example:** Market A starts rising at 09:00. Public news appears at 09:04. The first usable quote in market B comes at 09:10. By then, B has already risen from 100 to 108; at 09:30 it is at 109. If we are testing a decision made after the news, the move from 100 to 108 is not our result. From the available entry point, the price rises by just 1, about 0.93% before costs. If the actual offer to sell to us is higher still, less of the move is left.

That does not make the move in A irrelevant. It might help someone with a different rule, a faster source, or another instrument. It simply means we cannot borrow an earlier, better entry and credit the result to a later decision.

A candlestick comes with its own trap. Knowing the high and low of one bar does not necessarily tell us which came first. If touching both levels could have led to opposite outcomes, we cannot pick the favorable one without a reason. Better data can resolve it. Without those data, an honest result is a range or a position marked as unresolved.

**Try it:** B's last trade was at 108, but the first offer you could buy from was 108.50. At 09:30, you could exit at 108.70, not 109. What is left? Just 0.20 per unit before fees, not 1.00. If the round-trip fee is 0.25 per unit, the position loses money. That is the difference between looking at a chart and modeling an executable result.

Weather is another example. To assess a decision before an electricity auction, compare the forecast known at the time with the later price. Do not substitute measured generation or an improved forecast released the following day. Data on what actually happened can help explain the outcome. They cannot be moved backward in time and presented as prior knowledge.

<a name="chapter-04"></a>

## 4. Does one market lead another

![Illustration 4: Does one market lead another](figure-04-lead-lag.svg)

*① One shared cause. ② A leads B: a separate hypothesis that requires evidence.*

A similar direction does not show that market A drives market B. Two prices can rise together because expectations changed, risk appetite shifted, or both markets received the same news. They may also move together only during a specific period. The relationship can reverse when liquidity changes or some other information becomes more important.

In this guide, **leading** means asking a practical question: once we observe A, can we identify a move that has not yet occurred in B and that could still be accessed at a realistic price? An earlier timestamp in market A is not enough. If one market trades over the weekend and another opens on Monday, the lead could simply be a difference in their calendars.

Direction and proportionality are also different. “A rose 1% and B rose 2%” does not establish a two-to-one relationship. We'd need to see whether it repeats for smaller and larger moves, declines, quiet sessions, and different kinds of news. If a relationship only appears in one type of situation, that can still be interesting. We just cannot call it a universal rule.

A useful reference is what could be inferred from B alone. If both versions perform similarly, the extra information may sound impressive but add nothing in practice. If the difference disappears once delays and costs are included, that is an answer to the question of whether the information was useful for trading.

**Try it:** You have six events in which A moved first. In four, both markets received the same news while B was closed. In the other two, B was already open. Which cases give a better starting point for investigating a lead? The two open-market cases, but there are too few to make a strong claim. The other four can still teach us about different trading schedules. They do not need to be discarded; they need to be labeled correctly.

The same research method can move from crypto to FX and energy: watch the clock, compare with a simple alternative, account for costs, and seek an example that contradicts the idea. We do not assume the specific rules will travel with it. An edge in one place is no reason to apply the same decision everywhere.

<a name="chapter-05"></a>

## 5. What is left after costs

![Illustration 5: What is left after costs](figure-05-after-costs.svg)

*Chart move → executable price difference → result after fees. Fictional data.*

On a chart, the price change stands out. The result also depends on the difference between the bid and ask, fees, and order size. The **spread** is the gap between the best bid and the best ask. **Slippage** is the gap between the expected fill price and the price available or obtained under the relevant conditions. **Liquidity** is not just whether someone is trading. It is also how much you can buy or sell without moving the price materially.

**Fictional example in PLN:** The chart suggests buying at 100 and selling at 102. The executable offers imply buying at 100.60 and selling at 101.40. That turns two zlotys into eighty groszy. If the combined fee is ninety groszy, the result is **−0.10 PLN**, despite the rising chart. The difference between the chart marks and available quotes is already reflected in the modeled fill prices. We do not deduct it again as another cost.

| What we measure | Fictional value | What the number tells us |
|---|---:|---|
| Difference between chart prices | +2.00 PLN | Reference move, not a trading result |
| Difference between executable sale and purchase | +0.80 PLN | Result before fees |
| Total fees | −0.90 PLN | Cost of both sides of the trade |
| Result after fees | **−0.10 PLN** | What the model leaves after settlement |

A simple example will miss some costs. An instrument that requires financing can have a cost that depends on how long it is held. When changing contract month, distinguish the market move from the effect of switching contracts. If we calculate results in PLN but trade in another currency, the position's own return can differ from its change in PLN value. When a component applies to a test, it should have a line of its own.

It is important to compare the same scale. Profit on a single trade does not cancel out a loss on the whole portfolio. A fixed fee can be small on a large purchase and meaningful on a small one. A bigger order, in turn, may get a worse fill. “A bigger position earns the same percentage” and “more trades mean proportionally more profit” are assumptions, not findings.

A model can deduct commissions down to the cent. The bigger uncertainty may be whether the chosen size could be filled at the proposed entry price. If we only know the last traded price, we should show how a worse fill changes the result, or say that the data cannot resolve the question. Extra decimal places do not make an assumed entry more reliable.

**Try it:** A strategy wins eight times at 1 PLN and loses twice at 5 PLN. Does an 80% win rate mean a profit? No. The 8 PLN of gains minus 10 PLN of losses gives **−2 PLN** before fees. Alongside the win rate, a report needs the size of wins and losses and the size of any declines along the way.

<a name="chapter-06"></a>

## 6. When staying out makes sense

![Illustration 6: When staying out makes sense](figure-06-no-trade.svg)

*Four possibilities: a deliberate pass, missing data, a technical block, or no fill.*

Having no position is an outcome, but not every case means the same thing. If the system had valid data and they did not justify entering, it decided to stay out. If a current quote was unavailable, it lacked data. If a market was unsupported or a technical check failed, the system was blocked. To the portfolio, these situations can briefly look identical. They mean different things for what we learn.

| What happened | What “no trade” means |
|---|---|
| Information was available but did not justify entering | A deliberate decision to stay out |
| A current quote or important input was missing | The opportunity was not assessed; insufficient data |
| The instrument was unsupported or a check failed | A technical block, not a market signal |
| An attempted entry did not fill at an available price | No execution; we do not count a fictional trade |

When we assess a rule for skipping entries, we look beyond losses avoided. We also count gains missed. If a rule removed one loss of 8 PLN but skipped three wins of 4 PLN each, it reduced the result by 4 PLN in that simplified example. That does not automatically make it worthless. It may have reduced risk in unusually difficult conditions. But that effect should be described as such, not as an improvement in returns.

It helps to use three separate comparisons: holding cash, using the same setup without the extra filter, and using a simple reference for the same market. Cash tells us whether acting added anything at all. The unfiltered version helps assess whether the filter made the process better. A simple reference shows whether the complexity adds anything beyond a straightforward alternative. All comparisons need matching time windows, comparable risk, and consistent treatment of costs.

Once a position is open, the question changes. At entry, we ask whether the opportunity is justified. Later, we ask whether the original reason still holds. That is a research direction, not a claim that a feature is implemented. In particular, “it will recover” should not follow from how much a position has already lost. To study how open positions are managed, we need new information available at the time and a clear separation between a system decision and the scheduled end of a test.

<a name="chapter-07"></a>

## 7. How we distinguish an interesting result from evidence

![Illustration 7: How we distinguish an interesting result from evidence](figure-07-evidence.svg)

*Develop on one set of data; check on another.*

First, we state a question that can be proved wrong. “Market A sometimes helps” has no clear boundary. “In comparable events, adding information from A improves results after costs relative to the same approach without A” is something that can fail a test. We still need to decide in advance what counts as a comparable event and what improvement means. This public notebook explains the principle without publishing private criteria.

Next, separate the period in which the idea was developed from the period in which it is evaluated. Once we see a result and adjust the rule, that part of the data is no longer new. It can still help us learn, but it no longer offers an independent test. The problem grows if we try many versions and only talk about the winner. [Bailey and co-authors](https://escholarship.org/uc/item/4w1110bb) discuss overfitting in historical tests.

Independence matters, too. Five consecutive moves around the same news item may not be five independent pieces of evidence. Ten assets responding to one headline may say a lot about that event and very little about whether the same relationship will appear next month. A longer report does not fix that. We need different events, other periods, and clear limits on what we can infer.

We also check how results respond when assumptions change. Does the conclusion survive a worse fill? Does it depend on one exceptional day? Did it come from a market that was rising throughout the test? Do a few bad cases wipe out many small gains? Sensitivity analysis should look for when the idea stops working. It is not a competition to produce the prettiest table.

A negative or unclear outcome can lead to different honest reports. “This version lost after costs in this sample” is more specific than “we do not have enough data.” Both are different from “the test could not run for technical reasons.” None automatically proves that the idea is impossible, or that it will definitely work with a few tweaks. We record what the evidence does and does not resolve.

### What would convince us less, and what would convince us more

One profitable trade, a screenshot of a good week, a high win rate without the size of gains and losses, or a strong result on the same data used to build the rule would not convince us much. More persuasive evidence would show what was compared in advance, include failed cases, and hold up on new data after realistic costs. Even then, conditions can change.

<a name="chapter-08"></a>

## 8. Three public case studies

![Illustration 8: Three public case studies](figure-08-cases.svg)

*A: Crypto and oil. B: Electricity and wind. C: Losses avoided versus gains missed.*

All figures below are fictional. They are not extracts from NUMFECT's private journal, strategy settings, or instructions on when to place an order.

### A. Crypto over the weekend, oil on Monday

Important information appears on Saturday. Crypto is open and falls. Oil opens higher on Monday than it closed on Friday. On one chart, it is easy to say that crypto “got ahead of” oil. But both moves could have come from the same news. We saw crypto react first because it was trading, whereas the oil prices in this example were not available during the weekend.

**Question to test:** After Monday's open, does the weekend crypto move add anything beyond the public information and the opening gap itself? If most of the oil move happened between Friday and Monday, do not credit it to a trade opened on Monday. Compare only what remains after the first executable price.

**What could disprove it:** Once we account for the shared information and trading costs, the crypto observation does not improve the result. The chart may still look striking without supporting an edge. Daily data such as the [EIA Brent spot series](https://www.eia.gov/dnav/pet/hist/rbrteD.htm) are useful context, but they do not establish the fill price for a particular instrument.

### B. Cheaper electricity on Saturday despite weak wind

Imagine that the average electricity price is 400 PLN/MWh for Friday delivery and 240 PLN/MWh for Saturday. Someone assumes the wind must have come back. In this example, the wind forecast remains weak, but expected demand drops over the weekend. Someone else notices lower prices in a neighboring zone and singles that out as the cause. They might be right, but the two average prices do not tell us that.

**Question to test:** With similar wind and solar forecasts, does a change in expected demand help explain the change in price? Distinguish forecasts available before the auction, information about surrounding markets, and actual delivery-day data. Keep prices for different zones separate: a connection between markets does not mean they are identical products or that all moves have the same cause.

**What could disprove it:** Once other changes are included, the weekend effect disappears, or similar forecasts are followed by different outcomes in later sessions. One convincing Saturday does not establish a rule. The study can still be useful even if we only observe electricity and never simulate an electricity trade.

### C. A filter that avoids losses and removes wins

Imagine testing twenty fictional opportunities. Without an extra rule, the result is +12 PLN after costs. With a filter, eight positions are skipped, including some losers. Avoided losses total 9 PLN, but missed gains total 14 PLN. The filtered version ends at +7 PLN. A presentation could truthfully say “the filter avoided several losses” and still mislead the reader by leaving out the other half.

**Question to test:** Does the filter improve the thing we actually wanted to improve? If that was profit, not in this example. If we wanted a smaller maximum drawdown, the final result does not answer the question. We need to see how portfolio value changed along the way and compare risk.

**What could disprove it:** The filter does no better than skipping the same number of positions under similar conditions, or the effect disappears when we repeat the test in another period. Then we do not have evidence that the specific selection rule adds anything beyond trading less.

### A question for all three cases

For each case, write two sentences: “What did I know before the decision?” and “What did I only learn afterward?” If the second sentence changes what you are claiming the system knew earlier, the test needs a correction. Then ask what the result would have been if you had done nothing or made a simpler decision. Those three questions describe the work better than the final percentage alone.

<a name="chapter-09"></a>

## 9. What you will see in our reports

![Illustration 9: What you will see in our reports](figure-09-report.svg)

*A good public note answers five questions, including what was not proved.*

A public note should make sense without reading the code. It should answer five questions:

1. **What did we test?** One specific question, not a general promise of an edge.
2. **What did we use?** Simulated data, historical data, or public observations; where relevant, the period and categories of trading costs.
3. **What did we compare it with?** Cash, a simpler version, or another relevant benchmark.
4. **What happened, and where did it fail?** That includes a negative or inconclusive result.
5. **What does it not prove?** Technical execution, a research finding, and profitability in live markets are separate claims.

A public note might say: “We tested whether an extra source of information improved a replayed decision. After accounting for the delay before the information was usable, the effect did not hold up after costs. The result applies to this sample and does not resolve what happens in other periods.” It is less dramatic than “we found an edge,” but it tells the reader where things stand.

We will not assemble a headline figure from an outcome that nobody measured. A one-minute test that made a profit on synthetic prices is still one test. Multiplying it by the number of minutes in a day answers an arithmetic question, not what happened over a day. Tradeable opportunities, costs, and losses require a separate measurement. We do not turn hypothetical numbers into a marketing promise.

The boundary for publication is straightforward: we share questions, how we assess evidence, and carefully described findings that are appropriate to release. We do not share source code, private files, decision thresholds or settings, portfolio configurations, execution logs, credentials, or links to the project's private infrastructure. Readers can understand what we are testing without receiving instructions for recreating the engine.

At this stage, the main benefit for a future user is being able to inspect a decision without opening a live account. For the project, the benefit is equally concrete: we can drop weak ideas faster and spend more time on experiments that explain something. That counts as progress even in a week when the most important conclusion is “we do not know yet.”

<a name="chapter-10"></a>

## 10. Glossary and sources

![Illustration 10: Glossary and sources](figure-10-glossary.svg)

*Use shared definitions before comparing two reports.*

| Term | Plain meaning |
|---|---|
| Paper trading | Simulation with virtual capital, without real orders or money |
| Quote | An available bid or ask; not necessarily the last traded price |
| Spread | The gap between the bid and the ask |
| Slippage | The difference between the expected fill price and the price obtained |
| Benchmark | An alternative used to judge a result, such as holding cash |
| Drawdown | How far the value of a portfolio fell from an earlier peak |
| Lead | Whether an observation in one market helps assess a later move in another |
| Independent test | An evaluation on data not used to select the rule |
| Reference price | A value used for observation or valuation, not necessarily available for execution |

**Further reading:** [ENTSO-E: the European day-ahead market](https://www.entsoe.eu/network_codes/cacm/implementation/sdac/), [EIA: daily Brent spot observations](https://www.eia.gov/dnav/pet/hist/rbrteD.htm), [National Bank of Poland: exchange-rate publication schedule](https://nbp.pl/statystyka-i-sprawozdawczosc/kursy/informacja-o-terminach-publikacji-kursow-walut/), and [Bailey and co-authors: backtest overfitting](https://escholarship.org/uc/item/4w1110bb). These are educational references, not a list of private data providers or active integrations.

A good system should be able to answer “why?” and “what don't I know?” NUMFECT is being built so that both answers sit alongside the result.

[NUMFECT on X](https://x.com/NUMFECT)
