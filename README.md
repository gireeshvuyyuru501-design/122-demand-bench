# 122 · Demand Bench

Backtests three demand forecasts against past orders. Compare the last observed value, a moving average and a linear trend by weighted absolute percentage error.

**Author** [Girish Vuyyuru](https://github.com/gireeshvuyyuru501-design) · [GitHub repository](https://github.com/gireeshvuyyuru501-design/122-demand-bench) · [MIT license](LICENSE)

## Tools and verification

- Python 3.10+ and its standard HTTP server for local analysis
- HTML, CSS and JavaScript for the browser interface
- Python unittest and Playwright for automated checks
- Optional Ollama summaries with `qwen2.5:3b`. Verification used a mock. The ranking runs independently of Ollama.

## Screenshots

| [Sample input](example.json) | [Second scenario](scenario.json) |
| --- | --- |
| [![122 · Demand Bench sample results](demo.png)](demo.png) | [![122 · Demand Bench results after changing inputs](scenario.png)](scenario.png) |

## Business problem
Retail planners need a reproducible comparison of simple forecast methods on recent order history.

## Solution
The app backtests several transparent baselines and ranks them using recent forecast error.

## Architecture
Browser interface → local Python HTTP handler → Demand Bench engine → ranked JSON response.

## Run
Use Python 3.10+ with no package installation. From this directory run `python -m unittest -v`, then `python app.py`. Open http://127.0.0.1:8127 and stop with Ctrl+C before switching projects.

## Walkthrough
Edit the synthetic JSON in the left panel and rerun. The default leading row is **Linear trend** at 100 on a 0–100 scale (Backtest fit). Change one input and inspect the underlying evidence. Export the results for review.

## Implementation
Expanding-window backtesting compares last value, three-period mean and linear regression. Score is 100 minus weighted absolute percentage error, floored at zero. See [engine.py](engine.py) and [sample input](example.json). Browser → local Python HTTP handler → analysis → ranked JSON. POST /run accepts the example schema. Optional POST /brief sends the computed rows to local Ollama qwen2.5:3b with a 2048-token context and 180-second timeout. Generated text never changes the ranking.

## Boundaries
The best historical fit may not generalize. No promotions or holidays are modeled. Use synthetic inputs only. No authentication, persistence, or automatic business actions. Review generated text against the numbers. Before rollout, evaluate on held-out examples with domain owners and add access controls.

## Second run
Paste [scenario.json](scenario.json) into the input panel and select Run analysis.
