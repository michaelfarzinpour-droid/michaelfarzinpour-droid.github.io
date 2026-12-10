# Tableau build exercise (not a native workbook)

1. Open Tableau Desktop/Public and connect to `outputs/tableau_respondents.csv`. Confirm `id` is a dimension, `daily` is numeric 0/1, `age_band` is a dimension. Set `daily` default number format percentage.
2. Create sheet “Daily exposure by age”: Columns `age_band` (sort 18–34, 35–54, 55+); Rows `AVG(daily)`; marks Bar; add `COUNT(id)` to tooltip. Fix axis 0–1. Use high-contrast single-color bars.
3. Create overall KPI sheet: `AVG(daily)` and `COUNT(id)`. No weighting is applied. Add a filter for age band to both sheets only if the title and denominator respond.
4. Create a separate fixed-group interval sheet from `outputs/tableau_age_summary.csv`: columns age band, rows `lower`; Gantt marks sized by calculated field `[upper]-[lower]`. Label lower and upper; use a dual axis for daily_rate if desired and synchronize axes. Do not filter on variables absent from this aggregate; dynamic intervals require recalculation.
5. Assemble 1100×700 dashboard with descriptive title, KPI, bar chart and intervals. Add text: 1996 ANES teaching subset; unweighted; Wilson intervals assume simple sampling; not current prevalence. Include a text-equivalent table.
6. Verify 944 records, overall 30.51%, age band rates 14.35%, 24.70%, 51.70%. Save `.twbx` locally and export screenshot. Do not publish sensitive data. The browser dashboard is a reference prototype, not a Tableau workbook. Native rendering has not been tested.
