# Data dictionary

| File | Grain | Key | Measures and caveats |
|---|---|---|---|
| forecast.csv | Alternative scenario × annual year × allocated region | Scenario, Year, Region | StrokeEvents, IschemicEvents, LVOProxy, EligibilityProxy, AccessibleProxy, Procedures: annual event/procedure proxies. DeviceUnits: annual disposable count. TAMRevenue, SAMRevenue, MarketRevenue, IllustrativeCompanyRevenue: nominal USD. ASP: per-device USD, Share/Access/Adoption: fractions; nonadditive. |
| assumptions.csv | Scenario × parameter | Scenario, Parameter | Values, status and rationale. 2026 anchors and synthetic rates; source separately identified. |
| accounts.csv | Fictional hospital-like center | AccountID | IllustrativeAnnualVolume (annual procedures), Need/Readiness/Barrier/Evidence (ordinal 1–5), PriorityScore (0–100), Tier. No actual hospital association. |
| competitors.csv | Product entry | Company, Product | Category, source ID, public positioning and verification limitations; no share or performance measures. |
| sources.csv | Evidence reference | SourceID | Title, URL, source type, reviewed date, interpretation. |
| reimbursement.csv | Fictional case | Case | BaseOperating, DeviceAcquisition, OtherEpisodeCosts, ModeledOperatingPayment, ModeledPartialBalance in USD; RelativeWeight, WageIndex, LaborFraction are unitless. |
| sensitivity.csv | Base 2031 national driver × change | Driver, Change | Revenue, DeltaRevenue in nominal USD; one-factor-at-a-time differences. |
| lab_data.json | Nested export | n/a | All above tables plus scenario constants; dashboard data.js is identical in JS envelope. |
