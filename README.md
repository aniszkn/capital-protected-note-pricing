# Capital-Protected Note Pricing

How much must rates rise to offset a five-point increase in S&P 500 implied volatility?

[Download the dashboard](https://github.com/aniszkn/capital-protected-note-pricing/raw/refs/heads/main/dashboard.html) and open it in a browser. Change the starting rate or volatility to compare new issues.

![Five-year note pricing](preview.png)

Higher rates make the zero-coupon bond cheaper, leaving more money to buy calls. They also raise the call price. In this example, a rate of 3.98% restores the original participation after volatility rises from 20% to 25%. A rate of 4.82% buys 80% participation.

## Model

Five-year zero-coupon bond and European calls priced with Black–Scholes. The example uses a flat continuously compounded rate, a 1.5% dividend yield and no fees or credit spread. Principal protection depends on the issuer repaying at maturity.

## Run locally

Run `python app.py` with Python 3.9 or later. No packages are required. Run `python test_pricing.py` to check the 25 scenarios.

1. [pricing.py](pricing.py) prices the bond and call and finds the break-even rate in one-basis-point steps.
2. [analysis.py](analysis.py) compares the issue terms and builds the heatmap.
3. [app.py](app.py) generates the offline page from [template.html](template.html).
