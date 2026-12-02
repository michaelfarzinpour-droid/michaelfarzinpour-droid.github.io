# Global Video Marketing Strategy and Operations Lab
Independent AI-assisted fictional case; no Google or YouTube affiliation.

## Data
60 region-month records: five fictional clusters, January–December 2026. Generated deterministically with different starting audiences, linear growth trends and sinusoidal variation. All viewer and creator counts are aggregates. Monthly viewer snapshots cannot be added to estimate unique annual viewers.

## KPIs
Retention = retained / active viewers; qualified activation = qualified activations / acquired viewers; creator activation = activated / signed-up creators; cost per qualified activation = spend / qualified activations. Aggregate by summing numerators and denominators, never average regional rates unweighted.

## Planning and investment
Baseline December 2026; illustrative targets: active viewers +12%, retention +3 percentage points, creator activation +5 points, cost per activation -8%. Allocation uses user-entered nonnegative weights normalized to 100%. Effective spend is allocation times response multiplier divided by (1+cost inflation), with diminishing response above $3M: effective activations = min(spend,3M)/unit cost + max(spend-3M,0)*0.65/unit cost, times response multiplier / (1+inflation). Assumed costs per activation differ by lever. These are scenario outputs, not empirically estimated effects.

## Opportunity scoring
Five judgment dimensions scored 1–5; normalized weights total 100. Weighted sum divided by 5 yields score of 100. Trust risks override scores. Confidence is one input, not proof.

## Forecast
Ordinary least squares on months 1–9; months 10–12 holdout MAPE, then extrapolate 13–15 without refitting. No causal inference, confidence intervals, seasonality adjustment or real business forecast.

## QA
Unique region-month keys, retained and activated counts bounded by denominators, normalized allocation reconciles to budget. Reproduce using bundled Python and SQL. All data, budgets, case decisions and results are illustrative.

## Version 2.0 separate campaign sample
24,000 deterministic synthetic rows (seed 20261130), eight country scenarios, 12 months, three segments and five channels. Random treatment assignment; synthetic activation probability includes a 4.5-point treatment term with varying baseline by market/segment/channel. Retention is conditional on activation. Creator activation is only possible in creator prospects. Costs, value and complaints are constructed. This sample is NOT a decomposition of the original macro series.
Absolute ITT lift = treatment activation rate minus control activation rate. Unpooled normal approximate CI = difference ± 1.96 × sqrt(pC(1-pC)/nC + pT(1-pT)/nT). This is an illustrative test; market comparisons are exploratory and unadjusted. Complaint threshold is descriptive rather than a formal noninferiority test.
Financial scenario applies incremental fraction, response and contribution multipliers; contribution minus spend divided by spend yields marketing ROI. It excludes fixed costs and actual long-term platform economics. Quarterly pacing reconciles original annual spending to Q1 actual and redistributed Q2–Q4 allocation.
Negotiation choices use a transparent designed rubric (business value/evidence/execution/trust): balanced 4/4/3/4, rushed 3/1/4/0, weak escalation 1/2/1/3. Scores are fictional and not validated assessments.
