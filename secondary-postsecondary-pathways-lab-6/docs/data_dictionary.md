# Data specifications
All records fictional except public_evidence.csv (transcribed published aggregates). No PII. Primary keys must be unique and fields in binary columns must be 0/1.

| Table | Grain / key | Fields |
|---|---|---|
| synthetic_cohorts.csv | One student graduating cohort; student_id | district, school (nested), cohort (2016–23), treated (adopting district), post (2020+), exposure=treated×post, low_income (simulated indicator), rural (district indicator), gpa (2–4 baseline), dual_enrollment, cte, work_based_learning (subset CTE), advanced_coursework, enrolled (12 months), persisted (2 years, nested within enrolled), credential (3 years, nested within persistence), employed (separate outcome). All outcomes and participation indicators binary. |
| synthetic_followup.csv | student_id × wave, 3 rows each | district, school, cohort, low_income, exposure, wave (1–3), outcome_name (enrolled/persisted/credential), outcome (0/1 or blank), observed (1 if outcome known). Missingness deliberately depends on wave and low income. |
| synthetic_rd.csv | id; separate 8,000 students | school (1–80 fictional), score (continuous), running=score−70, eligible=1 if running≥0, low_income, enrolled. |
| synthetic_rct.csv | id; separate 4,800 students | school (1–80 fictional), offer (balanced random assignment), low_income, gpa, enrolled. No uptake field. |
| public_evidence.csv | Metric and population | period, value, unit, source_id; sources.md defines provenance. |
| model_results.csv | Model name | estimate, se, lower, upper, p, n, clusters, truth (generator coefficient; not real-world effect). Rates and coefficients in probability units. |
| event_study.csv | Year | estimate, lower, upper; 2019 reference set to zero. |
| trends.csv | cohort × treated | mean enrollment, size. |
| subgroups.csv | low_income × exposure | Mean of eight binary indicators, full cohort denominator. |
| missingness_bounds.csv | wave × exposure | n, missing, observed_rate, lower and upper extreme-case rates. |
| power_grid.csv | clusters × ICC | students_per_cluster, design_effect, mde. |
| validation.csv | Check | pass flag; structural/numerical checks do not prove identification. |
