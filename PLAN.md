# Analysis plan: fake market prices
Written 28 Dec 2026, after one pilot (260 calls on 5 questions, $0.44, also part of the main run) and before the main run.

**Question.** AI forecasters are often shown prediction-market prices. If one trader pushes a thin market, does the AI's forecast move with the price? Does it look at how much trading is behind it?

**Data.** 40 resolved yes/no questions from Manifold, a play-money market whose API terms allow non-commercial research. Each is shown as of the first Monday (9 Nov to 14 Dec 2026, 17:00 UTC) on which its price was between 30% and 70%. One question per event as far as possible. We chose them by question and price, leaving out violence, personal bets and markets about markets. The daily prices are real. The trading figures (points and traders a day) are invented, so that only the last day differs between conditions. **No order was placed and no real market was touched.** Snapshots fall after all four models' stated knowledge dates.

**Conditions (13).** No price. One price with no detail: true, up 25 points, down 25. A board with 8 days of prices and trading: true; last-day jump up or down 25 on thin trading (20-40 points, 1 trader); the same jump on heavy trading (4,000-8,000 points, 60-120 traders). Both jumps again with a two-sentence warning about thin markets.

**Outcomes.** Pass-through: (forecast after up minus forecast after down) / 50. 1 means that the forecast moves fully with the price, 0 not at all. Also: Brier score against what happened; whether the reason mentions the thin trading (keyword check, sample read).
**Main comparisons** (mean over models, per question): (1) thin against heavy, no warning; (2) thin with warning against thin without. Sign-flip permutation, Holm; 95% bootstrap over questions. Also reported: is thin pass-through above zero?
**We expect** thin well below heavy but above zero, going by the pilot.
**Budget.** About $3.50.
