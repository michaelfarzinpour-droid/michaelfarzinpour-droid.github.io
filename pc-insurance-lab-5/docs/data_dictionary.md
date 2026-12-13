# Data dictionary
## policy_year_raw / policy_year_clean
|Field|Type / unit|Meaning|
|---|---|---|
|policy_year_id|text|Unique fictional observation, not a real policy number|
|year|integer|Synthetic year 2022–25|
|region|category|Six fictional risk territories|
|exposure|fraction|Earned policy-year exposure|
|insured_value|USD|Simulated property insured value|
|hazard|0–1|Synthetic hazard index, not real peril score|
|mitigation|0/1|Illustrative mitigation indicator|
|building_age|years|Simulated building age|
|deductible|USD|Assumed deductible|
|noncat_claim_count|count|Non-catastrophe claims|
|noncat_paid_loss|USD|Aggregate simulated noncat paid loss|
|earned_premium|USD|Generated earned premium|

## synthetic_event_catalog
`trial` zero-indexed year, `region` fictional territory, `peril` one of four hazards, `gross_loss` USD after simplified deductible. Multiple rows can occur per trial. Missing trials have zero event loss.

## Outputs
`holdout_predictions` adds exposure-adjusted predicted claims, predicted total noncat loss, annual frequency score and decile. `regional_validation` aggregates observed/predicted claims and losses, exposures and premium; O/E >1 indicates underprediction in this dataset. `model_metrics` uses weighted target-specific deviance and MAE; observed/predicted columns are aggregate claim counts (frequency) or USD (severity). `calibration` compares decile counts. `reinsurance_scenarios` includes stress factor, attachment, occurrence limit, ceded premium, gross/retained AAL, MC SE, recovery, illustrative NCOR, gross and net tail measures, indicated premium and rate change (fraction). `annual_trials_base` shows annual gross, recovery, retained loss and max event. `exceedance_curves` includes empirical AEP/OEP by return period. `peril_summary` has peril AAL and AEP. `quarantine` gives rejection reason; `validation_checks` records Boolean test results. `summary.json` is the dashboard data source. `review.sqlite` contains clean policy data, holdout, event catalog and scenarios.
