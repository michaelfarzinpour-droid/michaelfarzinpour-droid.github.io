# California Property & Casualty Insurance, Catastrophe Risk, Ratemaking & Reinsurance Analytics Lab 5.0
**Independent AI-assisted portfolio simulation | December 2026 | Michael Farzinpour, MCM, MA, PhD**

Targeted to CDI Property & Casualty Data & Model Lead (JC-541963). This work sample contains synthetic data and simplified educational models, not CDI work, insurer records, an actuarial opinion, a commercial catastrophe model, a compliant rate filing, or evidence of actual market outcomes. No actual policyholder locations or personal data are used. California regulatory references are separate from modeled assumptions. Review the code and execute it independently before representing personal proficiency.

## Start here
Open `index.html` locally in a browser (standalone; no server or internet needed for analysis). The dashboard embeds results from the executed pipeline. The source register links to current public CDI context. Choose a catastrophe loss stress and treaty to compare outcomes; use the mock review gates to explore a decision. All amounts USD. No personal data are collected.

## Reproduce
Python 3.11+ recommended; `pip install -r requirements.txt`; then `python src/run_lab.py`. Fixed seeds; minor numerical variation across library/platform versions is possible. `python src/build_dashboard.py` refreshes the standalone dashboard from `results/summary.json`. Query `results/review.sqlite` with `src/review_queries.sql` (SQLite). All results produced by the Python run, except narrative judgment and source register. 

## Modules
1. Regulatory intake and evidence register. 2. Synthetic policy-year population and lineage. 3. Data validation and exception quarantine. 4. Exposure-weighted Poisson frequency GLM. 5. Gamma severity GLM. 6. Spline/GAM-style and tree/ensemble challenger models. 7. Chronological holdout and calibration. 8. Geographic risk segmentation and mitigation. 9. Stochastic four-peril event catalog. 10. AAL and occurrence/aggregate exceedance curves. 11. Excess-of-loss reinsurance layer and annual aggregate cap. 12. Illustrative net cost and rate indication bridge. 13. Stress scenarios and review of consumer impact. 14. Model governance, evidence gaps and decision exercise. 15. Reproducible SQL and QA. 16. Executive memo and project plan.

## Files
- `data/`: raw/clean policy-year records, catastrophe assumptions, synthetic event catalog.
- `results/`: holdout scores, segment/calibration tables, model metrics, scenarios, annual trials, exceedance curve, QA, quarantine, JSON, SQLite.
- `src/`: analysis, dashboard builder, SQL review queries.
- `docs/`: methodology, source register, decision memo, review plan, field dictionary.

## Key limitations
The frequency and severity datasets omit real development triangles, inflation normalization, coverage terms, expenses by line, historical catastrophe records, geospatial vulnerability, policyholder behavior and actual treaty contracts. The 2025 holdout consists of distinct synthetic policy-year IDs, not repeated policy longitudinal tracking. Region is a fictional category, not a county. Models are fixed specifications; not optimized or actuarially certified. The stress model scales already generated losses and is not a climate forecast. The illustrative cost of reinsurance is ceded premium less expected modeled recovery, NOT California Standard NCOR or an authorized variance. The rate bridge is a pedagogical cost-plus calculation, NOT the California regulatory maximum/minimum permitted premium calculation. No actual consumer affordability or access inference is supported.
