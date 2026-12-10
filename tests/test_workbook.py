"""Checks on the workbook's input data (the formulas are checked by recalculating, see README)."""

from pathlib import Path

import pandas as pd
import pytest
from openpyxl import load_workbook

BOOK = Path(__file__).resolve().parents[1] / "metro_parking_transportation_budget.xlsx"


@pytest.fixture(scope="module")
def actuals():
    return pd.read_excel(BOOK, sheet_name="Actuals")


def test_no_company_names_anywhere():
    wb = load_workbook(BOOK)
    text = " ".join(str(c.value) for ws in wb for r in ws.iter_rows() for c in r if c.value is not None)
    assert "laz" not in text.lower().replace("parking", "")


def test_every_month_has_all_seven_categories(actuals):
    counts = actuals.groupby("Date")["Category"].nunique()
    assert (counts == 7).all() and len(counts) == 23   # Jan 2025 to Nov 2026


def test_2026_totals(actuals):
    y = actuals[actuals["Year"] == 2026]
    assert y["Budget"].sum() == pytest.approx(792625, abs=1)
    assert y["Actual"].sum() == pytest.approx(792939, abs=1)


def test_every_category_within_5_percent_in_2026(actuals):
    v = actuals[actuals["Year"] == 2026].groupby("Category")[["Budget", "Actual"]].sum()
    assert ((v["Actual"] / v["Budget"] - 1).abs() < 0.05).all()
