"""One five-year note. Rates and volatilities are annual decimals."""
from math import exp, log, sqrt
from statistics import NormalDist

N = NormalDist().cdf
SPOT = 100
STRIKE = 100
NOMINAL = 100
YEARS = 5
DIVIDEND = 0.015


# 1. Reserve enough today to repay 100 at maturity.
def bond_price(rate):
    return NOMINAL * exp(-rate * YEARS)


# 2. Price one European call on the rebased index.
def call_price(rate, vol):
    width = vol * sqrt(YEARS)
    drift = rate - DIVIDEND + vol**2 / 2
    d1 = (log(SPOT / STRIKE) + drift * YEARS) / width
    d2 = d1 - width
    stock_leg = SPOT * exp(-DIVIDEND * YEARS) * N(d1)
    strike_leg = STRIKE * exp(-rate * YEARS) * N(d2)
    return stock_leg - strike_leg


# 3. One call gives full upside because spot and nominal both equal 100.
def participation(rate, vol):
    budget = NOMINAL - bond_price(rate)
    return budget / call_price(rate, vol)


# 4. Search in steps of one basis point, including both endpoints.
def required_rate(target, vol):
    for bp in range(1001):
        rate = bp / 10000
        if participation(rate, vol) >= target:
            return rate
    raise ValueError("Target unreachable up to 10%")


# 5. The investor keeps the participation locked in at issue.
def payout(index_return, share):
    return NOMINAL * (1 + share * max(index_return, 0))
