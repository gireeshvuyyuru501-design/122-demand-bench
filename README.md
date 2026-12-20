# 122 · Demand Bench

Which forecast wins on recent orders? A local decision-support prototype for Retail planning by Girish Vuyyuru.

## Business problem
Retail planners need a reproducible comparison of simple forecast methods on recent order history.

## Solution
The app backtests several transparent baselines and ranks them using recent forecast error.

## Architecture
Browser interface → local Python HTTP handler → Demand Bench engine → ranked JSON response.

## Technology stack
Python 3.10+, standard-library HTTP server, HTML/CSS/JavaScript, Playwright for browser verification.

![Live sample run](demo.png)

## Run
Use Python 3.10+ with no package installation. From this directory run `python -m unittest -v`, then `python app.py`. Open http://127.0.0.1:8127 and stop with Ctrl+C before switching projects.

## Walkthrough
Edit the synthetic JSON in the left panel and rerun. The default leading row is **Linear trend** at 100 on a 0–100 scale (Backtest fit). Change one input and inspect the underlying evidence. Export the results for review.

## Implementation
Expanding-window backtesting compares last value, three-period mean and linear regression. Score is 100 minus weighted absolute percentage error, floored at zero. See [engine.py](engine.py) and [sample input](example.json). Browser → local Python HTTP handler → analysis → ranked JSON. POST /run accepts the example schema. Optional POST /brief sends the computed rows to local Ollama qwen2.5:3b with a 2048-token context and 180-second timeout. Generated text never changes the ranking.

## Boundaries
The best historical fit may not generalize. No promotions or holidays are modeled. Use synthetic inputs only. No authentication, persistence, or automatic business actions. Review generated text against the numbers. Before rollout, evaluate on held-out examples with domain owners and add access controls.

MIT · Girish Vuyyuru

## Second run
Paste [scenario.json](scenario.json) into the input panel and select Run analysis.

![Changed inputs and results](scenario.png)
