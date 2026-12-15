# Technical findings | synthetic analyses only
## Executive summary
In an artificial policy expansion, the district/cohort fixed-effects DiD estimated a 4.66 percentage-point increase in enrollment (95% CI 1.77 to 7.55; true generator effect +6 pp). The pre-policy placebo was 1.19 pp (CI −2.70 to 5.08), and the joint event-study lead test p=.408. Neither proves parallel trends in a real study. The CITS immediate change was 1.46 pp (CI −4.03 to 6.95), with a differential slope −0.70 pp/year (CI −2.69 to 1.29); the estimates address different questions and the short series limits precision. The alternative model does not independently replicate the DiD.

A distinct sharp RD simulation produced a local eligibility effect of 6.96 pp at the primary ±10 window (CI 0.73 to 13.19; known +8 pp). The narrower ±5 window was less precise (5.83 pp; CI −2.95 to 14.61). The ±15 window produced 7.75 pp (CI 2.93 to 12.56). Uniform-window local linear conventional inference, not robust bias correction. The low-income covariate continuity estimate at ±10 was −0.37 pp (CI −5.67 to 4.93); inspect running-variable density using counts but do not infer absence of manipulation from a simple count comparison.

A separate individually randomized advising offer within schools estimated 4.72 pp (CI 2.07 to 7.38; known +4.5 pp). The comparison is assignment, not participation. Baseline GPA balance was close to zero. Distinct study populations mean the estimates must not be pooled or ranked as intervention effectiveness evidence.

## Equity and missingness
Subgroup DiD estimates were 1.66 pp for low-income and 6.88 pp for other-income students despite the same programmed +6 pp effect. Sampling variation can create apparent subgroup differences. Separate confidence intervals and significance levels do not establish a difference; use a prespecified interaction in actual studies. The follow-up file masks outcomes to demonstrate data loss: extreme-case rates vary by wave and exposure; inspect `missingness_bounds.csv`. These are descriptive rates, not effects. Credential and persistence rates use all graduates, and missing outcomes must not be coded as non-success.

## Public context and interpretation
The separate published evidence table shows 82% school availability in 2017–18, a 34% HSLS:09 participation estimate, and a 16-point parent-education participation gap (42 vs 26). These are different denominators/periods. Among 2013 public high school graduates ever enrolled by 2021, associate degrees as highest award were reported for 14% of CTE concentrators versus 9% of nonconcentrators. That comparison does not identify a CTE effect. The public evidence is not student-level data and is not used to fit simulated models.

## Recommendation to fictional partner
Before expanding any program, verify adoption timing and eligibility, assemble authorized longitudinal records, assess comparable trends and data completeness, and prespecify estimands. If feasibility allows, pilot an advising offer with randomized allocation; use qualitative work to understand participation barriers. Do not use this simulation as proof that any actual policy improves enrollment.

## Limitations
One deterministic synthetic draw, deliberately simple data-generating processes, no real district selection bias or pandemic differential shocks, conventional cluster inference, no robust RD bias correction, no causal missing-data adjustment, no qualitative interviews, no real student data linkage, no formal WWC evaluation. The 44 tests verify structural and computational properties, not causal identification or generalizability. Python executed; R replication untested. Public aggregate values transcribed from published source summaries; no raw microdata processed.
