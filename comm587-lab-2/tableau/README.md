# Tableau materials — native-format draft, not runtime verified

`ACS_broadband_draft.twb` is a hand-authored experimental Tableau workbook XML prototype referencing the companion CSV. It has been checked for XML parseability and field names only; Tableau Desktop/Public is not installed here. It may require repair or rebuilding. Do not describe it as a validated native workbook. The reference web dashboard is fully independent of Tableau.

1. Open the TWB in Tableau with `acs_broadband_intervals.csv` beside it. If Tableau rejects it, connect to the CSV directly and create the sheet below.
2. Drag `group` to Rows, `AVG(broadband_pct)` to Columns; use a bar mark and fix axis 0–100. Filter dimension to age; show published `moe90_pp` in tooltip. Do not sum rates.
3. For a true interval plot, use `lower90_pct` as start, calculated `[upper90_pct]-[lower90_pct]` as Gantt bar size; overlay the point estimate with a dual axis and synchronize.
4. Create a separate ANES source from `outputs/tableau_respondents.csv`: SUM(daily)/COUNT(id), age_band filter, labeled sample n. Create separate experiment sheet from experiment_summary.csv (no merging).
5. Assemble three clearly separated sheets in a dashboard. Add 1996/2021/synthetic labels, intervals and notes. Save a packaged TWBX and export screenshot. Compare exact marks to reference outputs. Record Tableau version and success/failure.
