# Assignment 1: Winnipeg Adopted Operating Budget

**The dataset:** *Adopted Operating Budget All Services (Unconsolidated)*, City of Winnipeg Open Data, https://data.winnipeg.ca/Assessment-Taxation-Corporate/Adopted-Operating-Budget-All-Services-unconsolidat/8mu8-qtp8/about_data.
Downloaded 2026-10-17 covering 13 budget years (2014 to 2026) across 50 city services.
Open Government Licence - Winnipeg.

**One row** is one financial budget record (`REVENUE` or `EXPENDITURES`) for a specific city service and sub-service in a given year. 2,862 rows.

**My questions:** Which city services have the highest net operating expenditures, and how do they compare year over year? How do multi-year financial projections compare to actual budget allocations?

**Main cleaning decisions:** removed commas and converted `Budget Year` and the three projection columns from text strings to numeric; left missing multi-year projections (`NaN`) blank for older years rather than faking forecasts; nothing dropped. Details in `prep.ipynb`.

**How to run:** Restart & Run All in `first-look.ipynb`, then `prep.ipynb` (writes `data/operating_budget_clean.csv`).