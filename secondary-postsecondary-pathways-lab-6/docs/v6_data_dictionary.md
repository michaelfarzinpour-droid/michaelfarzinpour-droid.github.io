# V6 data dictionary
All `v6_` datasets other than `v6_policy_51.csv` are synthetic. IDs are local to a file family. No linkage to actual people, schools, states or institutions.

| File | Key | Fields and interpretation |
|---|---|---|
| v6_cohorts.csv | id | district, school, state: fictional integer codes; cohort: graduation year; j: within-school-cohort index; adoption: first treated cohort, 0 never; exposed: treatment indicator; low_income binary; gpa continuous [2,4]; truth: programmed additive probability effect; enrolled/persisted/credential/employed: binary outcomes; cte/dual/ap/wbl: binary pathway measures. |
| v6_followup.csv | id + wave | state/district/school/cohort/low_income/exposed inherited from cohort; wave 1 enrollment, 2 persistence, 3 credential, 4 employment; outcome_name indicates outcome; observed 1/0; outcome binary or missing if observed=0. Measures are distinct outcomes, not repeated measurements of one construct. |
| v6_monthly_its.csv | month | month 0–71; post 1 starting month 36; after months since interruption truncated at 0; gap simulated treated-minus-control outcome probability. |
| v6_cluster_rct.csv | id | school: randomized cluster; offer assignment; takeup receipt; low_income and gpa baseline; full_outcome: simulated truth observable only for benchmark; observed missingness flag; outcome observed outcome or blank. |
| v6_observational_cte.csv | id | readiness standard normal baseline; low_income binary; cte exposure; employment binary outcome. |
| v6_policy_51.csv | state | US postal code (50 states + DC); eligibility and notification jurisdiction-level historical coding; as_of=2022-05. any_yes = at least one program Yes; explicit_no_only = only No; not_set_only = only not set; mixed_no_not_set = both; blank = missing source field. Source ECS program tables cited in methods. |
| v6_fictional_coding.csv | case | excerpt fictional text; coder_a/coder_b simulated nominal codes. |
| synthetic_rd.csv (V5 retained) | id | school, score, running=score−70, eligible=score≥70, low_income, enrolled. |

Results files contain point estimates, standard errors and confidence limits on probability scale (multiply by 100 for percentage points); `v6_group_time` records adoption cohort, year, event_time, treated indicator and bootstrap limits; `v6_dynamic` adds the number of contributing cohorts. `v6_aipw_scores` contains held-out predicted propensity, two outcome probabilities and influence score. `v6_rct_attrition` gives arm-level bounds on outcome means. `v6_validation` lists individual boolean checks. Refer to source code for exact generation and modeling.
