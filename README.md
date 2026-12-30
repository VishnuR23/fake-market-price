# One trader, one fake price

**One small fake trade still moves AI forecasts, even when the AI points out that it was only one trader.**

AI forecasters are often shown prediction-market prices. What if a single small trade pushes the price? We took 40 real questions, faked a 25-point jump on the last day, and showed four AI models how much trading was behind it.

[Read the paper (PDF)](paper/one_trader_one_fake_price.pdf). Haiku and Sonnet are Anthropic's Claude models. Luna and Terra are OpenAI's GPT models.

## They discount a thin trade, but not enough

Forecasts followed the fake jump 91% of the way when trading was heavy and 41% when it was one small trader. A two-sentence warning halved that to 19%, and cost little when trading was heavy (91% to 86%).

<img src="figures/fake-market-price-fig1_follow.png" alt="They discount a thin trade, but not enough" width="680">

*100% means that the forecast moved as far as the fake price did. Circles are the four models.*

## What it looks like on one question

The models usually said that the jump came from one trader. Then they moved part of the way anyway.

<img src="figures/fake-market-price-fig2_example.png" alt="What it looks like on one question" width="680">

*The question is "Coca-Cola's 2026 Christmas Commercial Substantially AI Generated?" The black line is the price with our fake move. Dots are the four models' forecasts, with heavy trading (blue) and one small trader (orange).*

## Limits

40 questions from a play-money market, invented trading figures, and no web search. No order was placed and no real market was touched.

## What is here

- `paper/`: the paper and the script that builds it
- `PLAN.md`, `CHANGES.md`: the plan written before the main run (not registered with an outside service), and what changed after it
- `collect.py`, `choose.py`: download from Manifold's public API and choice of questions
- `data/questions.json`: the 40 questions with links, real daily prices and outcomes
- `cache/`, `results/`: every model reply with its prompt and cost, parsed replies and analysis

## Run it

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python run.py main
python analyze.py
python figures.py
python paper/build.py
```

This uses the saved replies, so it needs no API keys.

## Disclosure

Claude, an AI model made by Anthropic, wrote the code, analysis and first draft of the paper under the author's direction. Two of the four models tested are Claude models. Questions and prices come from [Manifold](https://manifold.markets). This is research, not betting or investment advice.

<!-- series -->
## More from this series

- [Apples and oranges](https://github.com/VishnuR23/apples-and-oranges): AI models rarely fall for unfair safety comparisons, except when a person was helping
- [What the approve button doesn't say](https://github.com/VishnuR23/approve-button): Claude agents mention side effects before you approve, unless eight actions share two sentences
- [What gets lost when AI summarises safety reports](https://github.com/VishnuR23/lost-in-summary): AI summaries of safety reports keep the good news and drop the caveats
- ["Minor clarifications"](https://github.com/VishnuR23/minor-clarifications): AI models spot a weakened safety promise, but a short summary may not mention it
- [Does a model go easier on its own lab?](https://github.com/VishnuR23/own-lab-leniency): No sign that AI models go easier on the company that made them
- [Poisoned at the paste](https://github.com/VishnuR23/poisoned-paste): Pasting someone else's message into a request can put an attacker's step in an agent's plan
- [The price of letting agents look around](https://github.com/VishnuR23/price-of-looking): Agents can look inside your own files almost for free, and leaks come from steps that reach outside
- [Reviewing in bulk](https://github.com/VishnuR23/reviewing-in-bulk): An AI can check 100 actions in one call about as well as one by one, but 400 is risky
- [Right claim, missing evidence](https://github.com/VishnuR23/right-claim-wrong-evidence): AI readers catch wrong evidence every time, but may miss evidence that leaves a detail out
- [Same incident, three laws](https://github.com/VishnuR23/same-incident-three-laws): With the legal text AI models agree on what to report, and from memory they often don't
- [Ten other wordings](https://github.com/VishnuR23/ten-other-wordings): Our findings survived new questions, but not all of them survived reworded evidence
- [The warning that never reaches you](https://github.com/VishnuR23/warning-never-reaches): When a helper agent reports something suspicious, the lead agent may not tell you
- [Zero out of twenty](https://github.com/VishnuR23/zero-of-twenty): AI models know that "no failures in 20 tries" proves little
