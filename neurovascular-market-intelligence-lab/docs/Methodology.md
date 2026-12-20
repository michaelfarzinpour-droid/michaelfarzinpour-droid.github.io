# Methodology and evidence boundaries

## Research question
Where might U.S. acute ischemic stroke mechanical-thrombectomy disposable device demand grow under varying assumptions, and which evidence would justify a marketing or research investment? Scope excludes hemorrhagic stroke, capital equipment, services, medications, physician payments and non-U.S. sales.

## Data provenance
CDC01 is the only epidemiological sizing anchor: over 795,000 U.S. strokes annually, about 87% ischemic. We normalize to 795,000 for arithmetic, not a measured 2026 count. Source dates and limitations are in data/sources.csv. Manufacturer pages show listed products and positioning, not clinical superiority or real pricing. FDA and CMS sources define research and verification workflows. No observed claims or commercial data were acquired. All other numerical values are modeling choices, not literature estimates. Annual regional shares (18/21/38/23%) are illustrative allocations; do not interpret them as true epidemiology.

## Forecast mechanics
For scenario s, year y, t=y−2026, region r:
- strokes = 795,000 × (1 + stroke_growth)^t × region allocation
- ischemic = strokes × .87
- LVO proxy = ischemic × modeled LVO fraction
- eligibility proxy = LVO proxy × modeled eligibility fraction (not clinical eligibility)
- accessible proxy = eligibility proxy × min(1, access_2026 + access_step × t)
- procedure proxy = accessible proxy × min(1, adoption_2026 + adoption_step × t)
- disposable units = procedures × devices per procedure
- ASP = starting hypothetical net device price × (1+price growth)^t
- TAM = eligibility proxy × devices per procedure × ASP
- SAM = accessible proxy × devices per procedure × ASP
- realized device market = procedures × devices per procedure × ASP
- SOM/company revenue proxy = realized market × hypothetical company share (capped at 1).
Each procedure is counted once; multiple devices are represented explicitly as units. Company share is a modeled revenue allocation, not observed Stryker market share. The scenarios are alternatives (never additive), not probability quantiles. Forecast values are calculated annual flows; never sum market share or ASP across regions. Multi-year sums represent cumulative flows only and are not suitable for annual market comparison. All dollar values are nominal synthetic USD.
2026 is the model baseline; 2027–31 are five projection years. Growth, percentage point changes and market rates are independently adjustable. No backtest is claimed: without observed series, neither forecast accuracy nor statistical prediction intervals are established. Replace assumptions with audited, de-duplicated claims, customer research, contracted prices and eligible account data, then perform temporal holdout against actual volume. OAT sensitivity uses ± specified deltas on 2031 Base; change one starting input at a time, holding the other assumptions fixed. It is not uncertainty propagation.

## Reimbursement
CMS IPPS pays for inpatient discharges and adjusts payments using MS-DRG and hospital-specific factors. The simplified illustration uses fictional base operating amount × fictional relative weight × (labor fraction × wage index + 1 − labor fraction). Partial balance subtracts synthetic acquisition and other episode costs. It is not actual payment or margin: capital, outliers, transfers, DSH, IME, quality penalties, other adjustments and payer contract variation are omitted. FY 2027 CMS final rule and correction are the current reference; FY 2026 code family 025–027 is historical and not assignment advice. The user must consult qualified coding, Market Access and finance specialists using current grouper and claims.

## Account model
72 independent fictional accounts (four regions × three center proxies × six replicates); no real facility IDs. Sample is not calibrated to national forecast and never added to it. Seed 579752. PriorityScore = 100 × (.35 × volume/230 + .25 × need/5 + .20 × readiness/5 + .10 × (6−barrier)/5 + .10 × evidence/5). Ratings 1–5; volume ranges depend on fictional segment; illustrative thresholds ≥65 investigate, ≥45 monitor, otherwise defer. Weighting reflects analyst-selected judgment only; challenge through stakeholder weighting and real evidence. Never use as a sales lead list.

## Validation and source controls
Python tests check funnel ordering; scenario ordering; region reconciliation; unique keys; evidence references; payment math and sensitivity direction. A JavaScript VM test verified 1,080 Python/JavaScript forecast comparisons, ten view generators, selected filter states and download targets. The browser smoke-test script is supplied; it could not execute here because the local Chromium binary was missing and browser installation was blocked. Visual rendering and DOM interaction remain unverified. Power BI source schema validation does not verify Desktop opening, DAX execution, refresh or visual rendering. Document all changes, source timestamps, status and owner before a real approval workflow.
