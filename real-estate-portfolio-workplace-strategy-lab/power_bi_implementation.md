# Power BI implementation package — design specification
Not a native PBIX or evidence of a deployed Power BI report. Source CSVs provided.

## Model
- DimMarket: markets.csv, unique id, 1:* to DimProperty.market and survey.market.
- DimProperty: properties.csv unique id, 1:* to FactAttendance.property_id.
- DimDate: unique dates, 1:* to FactAttendance.date; mark as date table.
- FactAttendance: attendance.csv, one row/property/day. Integer attendance.
- PublicEvidence: public_market_evidence.csv, keyed to market_id; separate city ACS and BLS metro columns with source URLs. Do not aggregate rates across markets without denominators.
- FactSurvey: employee_survey.csv, one synthetic respondent; market only, no individual linkage to badge records.
- FactScenario: export scenario CSV for chosen assumptions; separate snapshot table, not a fact table with time-series grain.

## Power Query QA
Connect Text/CSV; enforce id text, date type, positive desk/SF/cost, and valid expiry. Group attendance by property/date and quarantine count != 1. Left anti join property to market and attendance to property; review unmatched rows. Group attendance by property and compare max against stored peak. Load dimensions only after uniqueness checks; use single direction filtering.

## DAX examples (table names above)
```
Leased SF = SUM(DimProperty[sf])
Annual Occupancy Cost = SUMX(DimProperty, DimProperty[sf]*(DimProperty[rent]+DimProperty[opex]))
Desks = SUM(DimProperty[desks])
Assigned Employees = SUM(DimProperty[employees])
Property Peak Sum = SUMX(VALUES(DimProperty[id]), CALCULATE(MAX(FactAttendance[attendance])))
Peak Desk Utilization = DIVIDE([Property Peak Sum],[Desks])
Daily Attendance = SUM(FactAttendance[attendance])
Survey Responses = COUNTROWS(FactSurvey)
Quiet Need Share = DIVIDE(SUM(FactSurvey[needs_quiet]),[Survey Responses])
```
Peak Desk Utilization uses sum of property-level daily maxima within the chosen period, not maximum aggregate daily attendance. DimDate filters attendance only. Avoid averaging site-level percentages; report weighted ratio.

## Report pages and tests
1. Portfolio: market slicer; SF, cost, desks and peak utilization cards; sortable property matrix.
2. Workplace: weekday heatmap, property detail, demand vs capacity; accessibility text.
3. Public evidence: city commute and income, metro unemployment separately. Source tooltips.
4. Scenario: import chosen snapshot; baseline vs selected annual cost, capacity failures, move cost.
5. QA: unmatched/duplicate counts and reconciliation. Suppress survey groups below 10.
Acceptance: all-retain baseline $16,569,915 and 1,780 desks; 720 attendance rows; 12 sites. Check filters against CSV totals and independently computed Python checks. No actual report execution or Power BI certification claimed.
