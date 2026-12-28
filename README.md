# Capital-Protected Note Pricing

**How much must rates rise to offset a five-point increase in S&P 500 implied volatility?**

In the five-year example below, participation drops from **71.83% to 60.01%** when volatility rises from 20% to 25%. A rate of **3.98%** restores the original terms, an increase of **98 basis points** from 3%. This is the first qualifying rate on a one-basis-point grid.

[Download the interactive dashboard](https://github.com/aniszkn/capital-protected-note-pricing/raw/refs/heads/main/dashboard.html) and open the saved HTML file in a browser. It works offline. Select a starting rate and volatility to explore 25 scenarios.

![Dashboard showing the break-even rate, three participation levels, heatmap and payoff](preview.png)

## How to read the result

- A zero-coupon bond costing 86.07 leaves 13.93 of every 100 for calls. At a call price of 19.39, that buys 71.83% upside participation using unrounded inputs.
- Higher volatility raises the call price to 23.21. With the same budget, the investor receives less upside.
- At a 3.98% rate the bond costs less. The option budget reaches 18.05, enough to offset both the volatility shock and the higher rate's effect on the call price.

These are alternative terms at issue. An existing investor keeps the participation agreed at purchase. The model excludes fees and default. Protection applies at maturity and depends on the issuer meeting its obligations.

## Run locally

Download the repository and unzip it. From the project folder run `python app.py` with Python 3.9 or later. No packages are required. The report opens in the default browser. In GitHub Codespaces, run `python -m http.server 8000` after generating the report and open **/dashboard.html** on the forwarded port.

## Follow the Python in order

1. [Pricing](pricing.py) calculates the bond, European call, participation, break-even rate and payoff.
2. [Analysis](analysis.py) compares three issues and calculates the 49 heatmap cells.
3. [Report](app.py) inserts the results into [the display template](template.html) and opens the page.

Run `python test_pricing.py` to check all 25 starting markets. The written example and screenshot use the original assumptions.
