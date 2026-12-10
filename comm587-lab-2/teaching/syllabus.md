# Proposed 14-week syllabus | Applied Quantitative Methods



Independent AI-assisted instructional prototype for COMM 587; not an official USC syllabus, course taught, approved curriculum or evidence of student outcomes. Prepared for applicant review; instructor should independently run, verify and adapt all materials.



## Course design

Graduate-level applied methods for students with introductory programming, statistics and data science. One weekly 150-minute meeting proposed: 25 min concept, 45 min worked example, 60 min lab, 20 min communication/debrief. Adapt pacing and accessibility to actual enrollment.

## Learning outcomes

By the end, students should be able to: (1) frame an analytical question and measurable outcome; (2) validate and document data; (3) select and interpret statistical methods with uncertainty; (4) implement reproducible Python, SQL and local Spark workflows; (5) communicate via Tableau and concise memos; (6) publish an ethically documented capstone.

## Proposed grading

Weekly labs 30%; methods and communication memo 15%; reproducibility checkpoint 15%; capstone 40%. Formative practice and revision before final grading.

## Weekly sequence



### Week 1 — Statistical reasoning & audience

**Outcome:** Distinguish an estimand, metric and decision.

**Activity:** Translate “odds ratio” into a plain-language sentence; identify audience and consequence.

**Submission:** Write a 120-word decision brief with one limitation.



### Week 2 — Data quality & ethics

**Outcome:** Validate grain, range, missingness, duplicates and source provenance.

**Activity:** Audit the ANES extract: check ID uniqueness, 0–7 exposure and missing fields.

**Submission:** Submit data dictionary and exception log.



### Week 3 — Exploratory analysis

**Outcome:** Select appropriate summaries and compare distributions.

**Activity:** Plot exposure frequency; compare median and mean; inspect age bands.

**Submission:** One annotated chart and denominator check.



### Week 4 — Sampling & uncertainty

**Outcome:** Distinguish probability sampling, selection and interval assumptions.

**Activity:** Compute Wilson intervals for daily exposure by age band.

**Submission:** Explain why sample intervals cannot establish national prevalence.



### Week 5 — Testing & effect size

**Outcome:** Define null and alternative, effect magnitude and practical relevance.

**Activity:** Compare synthetic message conversion with a two-proportion test.

**Submission:** Report percentage-point difference, interval and p-value.



### Week 6 — Correlation & multiple regression

**Outcome:** Interpret adjusted coefficients and inspect assumptions.

**Activity:** Fit TVnews ~ age/10 + college + income band with HC3 standard errors.

**Submission:** Write coefficient interpretation and model caveat.



### Week 7 — Logistic regression & validation

**Outcome:** Distinguish odds, probabilities and predictive quality.

**Activity:** Model seven-times-per-week exposure; evaluate a stratified holdout.

**Submission:** Report odds ratio, AUC, Brier score and limitations.



### Week 8 — Experiments & A/B testing

**Outcome:** Separate randomized assignment from observation.

**Activity:** Review balanced allocation and analyze every synthetic assigned record.

**Submission:** Specify decision threshold before analysis; discuss spillover.



### Week 9 — Apache Spark & PySpark

**Outcome:** Define schema, lazy evaluation, transformations and actions.

**Activity:** Run local Spark notebook; compare row counts and group results with Python.

**Submission:** Submit output and physical plan; explain shuffle.



### Week 10 — SQL & distributed processing

**Outcome:** Use aggregations, joins, partitions and query plans.

**Activity:** Reconcile SQLite and pandas; run equivalent Spark SQL; write Parquet.

**Submission:** Explain why a 2,400-row fixture is not a scale benchmark.



### Week 11 — Tableau & visual storytelling

**Outcome:** Build denominator-aware dashboard and accessible annotations.

**Activity:** Connect to respondent CSV; create age band bars and fixed-group intervals.

**Submission:** Submit a packaged workbook plus screenshot; label data historical.



### Week 12 — GitHub & reproducibility

**Outcome:** Structure repository, commit changes, and automate checks.

**Activity:** Clone or initialize a repo; run pipeline and tests; open a pull request.

**Submission:** Submit commit hash, README and QA evidence.



### Week 13 — Stakeholder translation

**Outcome:** State finding, uncertainty, action and constraint.

**Activity:** Present the ANES comparison to a newsroom analytics lead.

**Submission:** Two-minute readout and 150-word memo.



### Week 14 — Capstone & professional portfolio

**Outcome:** Integrate methods, engineering, visualization and audience communication.

**Activity:** Reproduce sample capstone; propose an independent question.

**Submission:** Submit notebook, dashboard, executive memo, repository and reflection.



## Capstone milestones

Week 4 question and data source; week 7 methods proposal; week 10 code and QA checkpoint; week 12 draft visualization and peer review; week 14 final presentation and repository.

## Learning support

Provide captions/transcripts, keyboard-accessible materials, alternative text for charts, clear rubrics and office hours. Offer equivalent static chart submission if Tableau access is unavailable. No private data in public repositories. Disclose AI assistance, verify all output, and explain reasoning independently. Actual accommodations, grading and academic integrity policy follow university requirements.
## Version 2.0 materials
Weeks 4, 11 and 13 additionally use the 17 published 2021 ACS aggregate broadband estimates, with 90% margins of error. The 70-slide deck, 14 weekly problem sets, answer key and instructor notes are in `lectures/` and `problem_sets/`. The capstone exemplar is separately reproducible in `sample_capstone/`. Use the verification record to distinguish the executed Python cases from pending Spark and Tableau demonstrations.
