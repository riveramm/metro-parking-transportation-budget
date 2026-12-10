"""Draw the README charts from the workbook's own numbers.

The workbook's formulas must be calculated first: open it in Excel and save, or run
    soffice --headless --convert-to xlsx --outdir calc metro_parking_transportation_budget.xlsx
then:
    python make_charts.py calc/metro_parking_transportation_budget.xlsx
"""

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

ROOT = Path(__file__).resolve().parent
BLUE, ORANGE, GREY, RED = "#2f6690", "#e07a2f", "#9aa5b1", "#c0392b"


def axes(w=8, h=4.2):
    fig, ax = plt.subplots(figsize=(w, h), dpi=130)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.tick_params(labelsize=9)
    return fig, ax


def trend_chart(book):
    t = pd.read_excel(book, sheet_name="Trends", header=2).dropna(subset=["Actual"])
    t = t[t["Month"].astype(str).str.match(r"^[A-Z][a-z]{2}-\d{2}$")]
    fig, ax = axes()
    x = range(len(t))
    ax.plot(x, t["Actual"] / 1000, color=BLUE, marker="o", markersize=3, label="Actual")
    ax.plot(x, t["Budget"] / 1000, color=GREY, linestyle="--", label="Budget")
    ax.plot(x, t["3-mo Rolling Avg"] / 1000, color=ORANGE, label="3-month rolling average")
    ax.set_xticks(list(x)[::2])
    ax.set_xticklabels(list(t["Month"])[::2], fontsize=8, rotation=45)
    ax.set_ylabel("Monthly spend ($K)")
    ax.set_title("Monthly spend tracks budget, with a summer peak", loc="left", fontsize=12, fontweight="bold")
    ax.legend(fontsize=8, frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=3)
    fig.tight_layout()
    fig.savefig(ROOT / "reports" / "monthly_trend.png")


def variance_chart(book):
    a = pd.read_excel(book, sheet_name="Actuals")
    v = a[a["Year"] == 2026].groupby("Category")[["Budget", "Actual"]].sum()
    v["pct"] = 100 * (v["Actual"] - v["Budget"]) / v["Budget"]
    v = v.sort_values("pct")
    fig, ax = axes(h=3.8)
    ax.barh(v.index, v["pct"], color=[RED if p > 0 else BLUE for p in v["pct"]])
    ax.axvline(0, color="black", linewidth=0.8)
    for side in (-5, 5):
        ax.axvline(side, color=ORANGE, linestyle="--", linewidth=1)
    for y, p in enumerate(v["pct"]):
        ax.text(p + (0.15 if p >= 0 else -0.15), y, f"{p:+.1f}%", va="center",
                ha="left" if p >= 0 else "right", fontsize=8)
    ax.set_xlim(-6, 6)
    ax.set_xlabel("2026 variance vs budget, Jan-Nov (%); dashed lines = 5% flag threshold")
    ax.set_title("Every category is within 5% of budget", loc="left", fontsize=12, fontweight="bold")
    fig.tight_layout()
    fig.savefig(ROOT / "reports" / "variance_by_category.png")


if __name__ == "__main__":
    book = sys.argv[1] if len(sys.argv) > 1 else "calc/metro_parking_transportation_budget.xlsx"
    trend_chart(book)
    variance_chart(book)
    print("Wrote reports/monthly_trend.png and reports/variance_by_category.png")
