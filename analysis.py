"""Build the tables behind the dashboard using the pricing functions."""
from pricing import bond_price, call_price, participation, payout, required_rate


# 1. Compare three new issues at the same maturity.
def scenario(rate, vol):
    initial = participation(rate, vol)
    higher_vol = vol + 0.05
    shocked = participation(rate, higher_vol)
    restored_rate = required_rate(initial, higher_vol)
    restored = participation(restored_rate, higher_vol)

    return {
        "rate": rate, "vol": vol, "higher_vol": higher_vol,
        "initial": initial, "shocked": shocked, "restored": restored,
        "restored_rate": restored_rate,
        "bp": round((restored_rate - rate) * 10000),
        "target_rate": required_rate(0.80, higher_vol),
        "budget": 100 - bond_price(rate),
        "call": call_price(rate, vol),
        "higher_call": call_price(rate, higher_vol),
        "new_budget": 100 - bond_price(restored_rate),
        "new_call": call_price(restored_rate, higher_vol),
        "payments": [payout(0.20, share) for share in [initial, shocked, restored]]
    }


# 2. Calculate participation for each rate and volatility pair.
def heatmap():
    rows = []
    for vol in range(10, 41, 5):
        row = []
        for rate in range(7):
            row.append(participation(rate / 100, vol / 100))
        rows.append(row)
    return rows
