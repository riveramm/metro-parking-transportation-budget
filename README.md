# Metro Parking Transportation Budget (Excel)

**Practice data, learning project.** Every figure is made up.

![Monthly trend](reports/monthly_trend.png)

## The question
Is a transportation department's spending on budget, what's driving the changes from one year to the next, and can it afford to take on a new contract?

## The data
23 months of practice data (January 2025 to November 2026) for a transportation department, by month and by seven cost categories: personnel, fuel, maintenance, insurance, leases and depreciation, telematics and software, and training and compliance. It also includes monthly volume: vehicle-hours, service-hours, miles, trips and active vehicles.

## What I built
One Excel workbook, `metro_parking_transportation_budget.xlsx`, with live formulas and Excel Tables (`tblActuals`, `tblVolume`), so new months flow through automatically:

| Tab | What it does |
|---|---|
| Budget | Annual budget by category |
| Actuals | Monthly budget against actual by category, with variance formulas |
| Volume | Monthly vehicle-hours, service-hours, miles, trips and vehicles |
| KPI | Cost per vehicle-hour, fuel cost per mile, maintenance per vehicle, cost per trip and utilization, January to November 2025 against the same months of 2026 |
| Variance | 2026 budget against actual with flags over 5%, a monthly variance grid, and a year-over-year cost bridge |
| Trends | Monthly actual against budget, a 3-month rolling average and year-over-year %, with charts |
| RFP Feasibility | Tests whether a contract bid meets a target margin and fits the budget |
| Pivot Summary | Spend by category and year with `SUMIFS`, plus steps to build a native PivotTable |

## What I found (practice data)
- **2026 spending is on budget:** $792,939 against $792,625 through November, a 0.04% difference. Every category is within the 5% flag.
- **Costs were nearly flat, but each hour cost more.** Comparing the same months (January to November), spending rose 0.7%, from $787,550 to $792,939. The cost bridge splits the $5,389 increase into a **volume effect of −$5,617** (0.7% fewer vehicle-hours) and a **rate effect of +$11,006** (each hour cost more). Cost per vehicle-hour rose 1.4%, from $70.22 to $71.21.
- **Personnel cost per service-hour rose 3.2%,** the biggest rate increase, so it's the line to watch.
- **RFP test:** a 3-year contract at $120 per service-hour would earn a 23.7% margin, above the 15% target, with a break-even rate of about $91.60. But it needs about $1.02 million more budget a year, funded by the contract revenue, because the current budget is already running about $15,000 short at the 2026 pace.

![Variance by category](reports/variance_by_category.png)

## How I'd use this at work
- Review the Variance tab each month and look into anything flagged over 5%.
- Use the cost bridge to explain a change to leadership: "We ran slightly fewer hours, but each hour cost more, so spending still went up."
- Run the RFP tab before bidding, so price, margin and the budget ask are clear up front.

## Check the formulas
The workbook has no formula errors when recalculated. To check yourself, open it in Excel, or run:
```bash
soffice --headless --convert-to xlsx --outdir calc metro_parking_transportation_budget.xlsx
pip install -r requirements.txt
python make_charts.py calc/metro_parking_transportation_budget.xlsx   # redraws the charts
pytest
```

## Tools
Excel (formulas, `SUMIFS`, Excel Tables, conditional formatting, charts), Python (pandas, matplotlib, pytest)

## Copyright
© 2026 Melanie Rivera. All rights reserved. Shared as a portfolio for viewing. Please don't copy, reuse or redistribute this work without permission.
