# Adult Technology Education, Workforce Development & Evaluation Leadership Lab 5.0
Independent AI-assisted fictional portfolio project, December 2026. Not commissioned by or affiliated with Per Scholas. No actual learner records, participant interviews, professional program evaluation, Salesforce access or observed employer outcomes. Public evidence review is distinct from synthetic analysis.

## Open and explore
Extract ZIP and open `index.html`; 20 modules, live cohort filters and 40 decision exercises work offline. `briefing.html` is a 40-slide HTML briefing. To host on GitHub Pages publish all files at the repository root. No deployment has occurred.

## Reproduce from project root
Install `numpy pandas scipy statsmodels scikit-learn`, then run:
```
python analysis/build.py
python analysis/upgrade.py
python analysis/qualitative_v5.py
python analysis/verify_sql.py
```
`build.py` regenerates the original Version 4 baseline; `upgrade.py` preserves its outcomes and adds separate V5 fixtures. Workbook generation: `python analysis/management_workbook.py` (requires artifact_tool). Browser module additions are already built; `extend_interface.py` is a one-time migration script intended for V4 originals, not rerun on V5. No native Tableau/Salesforce/R execution: Tableau build guide and ready extracts, Salesforce-style schema and SOQL templates, unexecuted R companion included. The 35 SQL queries are SQLite only.

## Start here
- `docs/advanced_methods.md`: executed quasi-experimental rollout, GEE, mixed model, IPW, sensitivity, power.
- `docs/evidence_review.md`: eight public source records (targeted narrative review, overlapping reports identified).
- `docs/crm_and_governance.md`: staging, exception workflow, SOQL and data lineage.
- `docs/qualitative_methods.md`: 480 authored vignettes and synthetic coder exercise, joint display.
- `docs/department_operations.md` and `docs/department_management.xlsx`: annual agenda, capacity model, portfolio tracker, triage and procurement.
- `docs/evaluation_strategy.md` and `docs/instruments_and_grant.md`: V4 baseline strategy, instruments and illustrative $180,000 grant plan.
- `docs/verification.md`: executed tests and outstanding limitations.

## Interpret responsibly
No program-versus-no-program effect; randomized coaching offer ITT on completion is separate from the nonrandom rollout fixture and its practice completion outcome. Respondent-only employment and earnings estimates are vulnerable to missingness. IPW is sensitivity under MAR, not a solution to outcome-dependent missingness. Quasi-experimental recovery demonstrates programmed assumptions, not actual effects. Qualitative evidence is authored, not collected. Do not use these materials as proof of professional tenure or native Salesforce/Tableau experience.
