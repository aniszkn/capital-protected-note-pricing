"""Run python app.py to build and open a self-contained offline report."""
import json
import webbrowser
from pathlib import Path
from analysis import heatmap, scenario

folder = Path(__file__).resolve().parent


def build_report():
    # Precompute each selectable market in Python.
    markets = {}
    for rate in range(1, 6):
        for vol in range(15, 36, 5):
            markets[f"{rate}-{vol}"] = scenario(rate / 100, vol / 100)

    # The HTML template handles only presentation.
    template = (folder / "template.html").read_text(encoding="utf-8")
    page = template.replace("MARKET_DATA", json.dumps(markets))
    page = page.replace("GRID_DATA", json.dumps(heatmap()))
    report = folder / "dashboard.html"
    report.write_text(page, encoding="utf-8")
    return report


if __name__ == "__main__":
    report = build_report()
    print(report.as_uri())
    webbrowser.open(report.as_uri())
