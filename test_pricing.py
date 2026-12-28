"""Run python test_pricing.py to check all 25 starting markets."""
from math import isclose
from analysis import heatmap, scenario
from pricing import bond_price, call_price, participation, payout

assert isclose(call_price(0.03, 0.20), 19.39208878)
assert scenario(0.03, 0.20)["bp"] == 98
assert scenario(0.03, 0.20)["target_rate"] == 0.0482
assert all(row[0] == 0 for row in heatmap())

for rate in range(1, 6):
    for vol in range(15, 36, 5):
        s = scenario(rate / 100, vol / 100)
        assert isclose(s["budget"] * (1 + s["budget_change"]), s["new_budget"])
        assert isclose(s["higher_call"] * (1 + s["call_change"]), s["new_call"])
        assert isclose(s["shocked"] + s["participation_points"] / 100, s["restored"])
        p = s["initial"]
        assert isclose(bond_price(s["rate"]) + p * s["call"], 100)
        assert payout(-0.4, p) == 100
        assert isclose(payout(0.2, p), 100 + 20 * p)
        assert s["shocked"] < p <= s["restored"]
        assert participation(s["restored_rate"] - 0.0001, s["higher_vol"]) < p
        assert participation(s["target_rate"], s["higher_vol"]) >= 0.8
        assert participation(s["target_rate"] - 0.0001, s["higher_vol"]) < 0.8

print("All 25 starting markets passed.")
