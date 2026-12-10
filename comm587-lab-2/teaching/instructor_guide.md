# Instructor guide and answer notes

Independent AI-assisted instructional prototype for COMM 587; not an official USC syllabus, course taught, approved curriculum or evidence of student outcomes. Prepared for applicant review; instructor should independently run, verify and adapt all materials.

## Week 1: Statistical reasoning & audience
**Prompt:** Translate “odds ratio” into a plain-language sentence; identify audience and consequence.

**Answer / feedback:** An estimand is a target quantity, not a chart. An odds ratio is not a probability ratio.

**Assessment:** Write a 120-word decision brief with one limitation.

## Week 2: Data quality & ethics
**Prompt:** Audit the ANES extract: check ID uniqueness, 0–7 exposure and missing fields.

**Answer / feedback:** 944 unique generated IDs; no missing selected fields; IDs are not source identifiers.

**Assessment:** Submit data dictionary and exception log.

## Week 3: Exploratory analysis
**Prompt:** Plot exposure frequency; compare median and mean; inspect age bands.

**Answer / feedback:** Mean 3.73; median 3; 288 of 944 reported seven times per week.

**Assessment:** One annotated chart and denominator check.

## Week 4: Sampling & uncertainty
**Prompt:** Compute Wilson intervals for daily exposure by age band.

**Answer / feedback:** Weights and survey design variables are unavailable in the extract; intervals are illustrative simple-sample intervals.

**Assessment:** Explain why sample intervals cannot establish national prevalence.

## Week 5: Testing & effect size
**Prompt:** Compare synthetic message conversion with a two-proportion test.

**Answer / feedback:** 5.58 pp; approximate 95% CI 2.03–9.13 pp; p=.00210; synthetic only.

**Assessment:** Report percentage-point difference, interval and p-value.

## Week 6: Correlation & multiple regression
**Prompt:** Fit TVnews ~ age/10 + college + income band with HC3 standard errors.

**Answer / feedback:** 0.667 additional exposures/week per decade, adjusted association; bounded outcome may violate linear model assumptions.

**Assessment:** Write coefficient interpretation and model caveat.

## Week 7: Logistic regression & validation
**Prompt:** Model seven-times-per-week exposure; evaluate a stratified holdout.

**Answer / feedback:** Age OR 1.63 per decade, holdout AUC .755, Brier .180; no causal or national claim.

**Assessment:** Report odds ratio, AUC, Brier score and limitations.

## Week 8: Experiments & A/B testing
**Prompt:** Review balanced allocation and analyze every synthetic assigned record.

**Answer / feedback:** Illustrative 2.03–9.13 pp interval; real experiment requires implementation and valid randomization.

**Assessment:** Specify decision threshold before analysis; discuss spillover.

## Week 9: Apache Spark & PySpark
**Prompt:** Run local Spark notebook; compare row counts and group results with Python.

**Answer / feedback:** Expected control 292/1200, plain language 359/1200. Spark exercise not executed in authoring environment.

**Assessment:** Submit output and physical plan; explain shuffle.

## Week 10: SQL & distributed processing
**Prompt:** Reconcile SQLite and pandas; run equivalent Spark SQL; write Parquet.

**Answer / feedback:** Same grouped rates; partitioning does not automatically improve every query.

**Assessment:** Explain why a 2,400-row fixture is not a scale benchmark.

## Week 11: Tableau & visual storytelling
**Prompt:** Connect to respondent CSV; create age band bars and fixed-group intervals.

**Answer / feedback:** Use AVG(daily), COUNT(id), and 0–100% axis; filter-specific intervals must be recalculated.

**Assessment:** Submit a packaged workbook plus screenshot; label data historical.

## Week 12: GitHub & reproducibility
**Prompt:** Clone or initialize a repo; run pipeline and tests; open a pull request.

**Answer / feedback:** CI configuration is supplied but not run on GitHub; do not commit private data.

**Assessment:** Submit commit hash, README and QA evidence.

## Week 13: Stakeholder translation
**Prompt:** Present the ANES comparison to a newsroom analytics lead.

**Answer / feedback:** Historical association supports a follow-up question, not targeting or a current media strategy.

**Assessment:** Two-minute readout and 150-word memo.

## Week 14: Capstone & professional portfolio
**Prompt:** Reproduce sample capstone; propose an independent question.

**Answer / feedback:** Assess reproducibility, methodological judgment, clarity and honest disclosure.

**Assessment:** Submit notebook, dashboard, executive memo, repository and reflection.