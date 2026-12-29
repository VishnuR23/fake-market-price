# One trader, one fake price

AI forecasters are often shown prediction-market prices. This project tests what happens when a single small trade pushes the price: does the AI's forecast move with it, even when the AI can see how little trading is behind it?

**Paper:** [paper/one_trader_one_fake_price.pdf](paper/one_trader_one_fake_price.pdf)

![Main result](figures/fake-market-price-fig1_follow.png)

- **They look at the trading.** Forecasts followed a fake jump 91% of the way when trading was heavy and 41% when it was one small trade.
- **But they still move.** The models usually pointed out that the jump was one trader, and then followed it part of the way anyway.
- **A two-sentence warning halves it,** from 41% to 19%, and costs little when trading is heavy (91% to 86%).

Limits: 40 questions from a play-money market, invented trading figures, and no web search. No order was placed and no real market was touched.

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
