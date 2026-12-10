# Instructor lecture notes | Version 2.0

Use the five slides per week as a teaching sequence: 10 min opener, 25 min concept, 35 min worked example, 60 min lab, 20 min feedback/debrief (150 min). Adjust to actual course schedule. Instructor must independently execute examples.

## Week 01 — Question, estimand and audience

**Concept:** Distinguish a decision, population, observable metric and estimand. Define the unit of analysis before choosing a method. Separate descriptive, predictive and causal questions.

**Worked example:** Newsroom asks which age groups report frequent TV news. Define outcome as reported seven exposures per week, not time spent or actual viewing.

**Lab:** Inspect data/anes96_media.csv. Calculate the sample proportion 288/944; specify who is and is not represented.

**Debrief:** Lead with the measured behavior and year; avoid a claim about all Americans today.

**Formative feedback:**
- What is the unit in the ANES extract? — One historical respondent; generated IDs identify rows, not people outside the extract.
- Calculate the daily-exposure percentage. — 288 / 944 × 100 = 30.51%.
- Rewrite “age causes news consumption.” — In this 1996 unweighted teaching subset, older respondents reported more frequent TV news; the association does not establish causation.

**Assessment:** 10 points: method 4, correct evidence 3, interpretation and limits 3. Provide feedback identifying one improvement and one strength.

## Week 02 — Data provenance, ethics and quality

**Concept:** Validate keys, ranges, types, missingness and source scope. Record exceptions rather than silently dropping rows. Distinguish original fields from derived ones.

**Worked example:** TVnews must be 0–7; generated respondent IDs must be unique. ACS group estimates are not records of individuals.

**Lab:** Inject a duplicate ID, a missing age and a TVnews value of 9 into a copy. Build a reject log; preserve original data.

**Debrief:** Report excluded rows, rule and effect on denominator. Never disclose or infer identities.

**Formative feedback:**
- Why keep the raw copy? — Auditability and reproducibility; corrections should be traceable.
- Which three checks detect injected errors? — ID uniqueness, age null check, TVnews range check.
- Can ANES rows be joined to ACS subgroup totals by age? — No individual-level linkage exists; aggregation level, year and age bands differ.

**Assessment:** 10 points: method 4, correct evidence 3, interpretation and limits 3. Provide feedback identifying one improvement and one strength.

## Week 03 — Exploration and visual reasoning

**Concept:** Use counts, medians, distributions and denominators. Compare rates, not just numerators. Identify outliers without presuming error.

**Worked example:** ANES daily counts: 34/237, 102/413, 152/294. A rate comparison differs from a count comparison.

**Lab:** Use groupby and agg to recreate age summary. Plot rates on 0–100% scale with labeled denominator and year.

**Debrief:** Describe the pattern and ask what alternative explanations remain.

**Formative feedback:**
- Calculate the rates for 18–34 and 55+. — 14.35% and 51.70%.
- Calculate the difference in percentage points. — 37.35 percentage points, rounded.
- Why not compare just 34 vs 152? — Group sizes differ; counts alone mix prevalence with group size.

**Assessment:** 10 points: method 4, correct evidence 3, interpretation and limits 3. Provide feedback identifying one improvement and one strength.

## Week 04 — Sampling and uncertainty

**Concept:** Confidence intervals depend on sampling and assumptions. Wilson intervals for a simple binary sample differ from published design-based survey margins.

**Worked example:** ACS 2021 broadband: householders 65+ 80.7% ±0.1 pp (90% MOE); 35–44 95.4% ±0.1 pp.

**Lab:** Calculate published intervals for all 17 ACS groups and chart age estimates. Use ANES Wilson intervals separately; do not treat population totals as n.

**Debrief:** Explain both precision and limitations; subscription is not use or quality.

**Formative feedback:**
- What is the published 90% interval for 65+? — 80.6%–80.8% (rounded).
- Compute the descriptive age gap. — 95.4 − 80.7 = 14.7 pp.
- Why not use 34,280,000 as sample n? — It is a survey-weighted estimated household population, not the underlying sample; design-based uncertainty is published separately.

**Assessment:** 10 points: method 4, correct evidence 3, interpretation and limits 3. Provide feedback identifying one improvement and one strength.

## Week 05 — Testing, effect size and decision thresholds

**Concept:** State hypotheses, choose alpha and estimate effect with interval. Statistical significance is not the same as practical value; use predeclared decision rules.

**Worked example:** Synthetic experiment: 292/1,200 control, 359/1,200 treatment. Two-proportion test uses pooled null SE; unpooled SE for approximate difference CI.

**Lab:** Compute difference, CI and p-value. Before looking, set a 3 pp minimum practical effect; evaluate estimate and interval against it.

**Debrief:** Recommend further validation if uncertainty includes effects below the practical threshold.

**Formative feedback:**
- Calculate absolute lift. — 67/1,200 = 5.58 pp.
- Does p=.00210 imply a 99.79% chance of improvement? — No; p is a tail probability under the null and assumptions.
- Is every value in the 95% CI above 3 pp? — No. 2.03–9.13 pp includes effects below 3 pp.

**Assessment:** 10 points: method 4, correct evidence 3, interpretation and limits 3. Provide feedback identifying one improvement and one strength.

## Week 06 — Correlation and multiple regression

**Concept:** OLS estimates a conditional mean. Encode categorical predictors, assess residual patterns, leverage and bounded outcome issues. HC3 adjusts standard errors, not omitted-variable bias.

**Worked example:** Historical model: TVnews ~ age/10 + college + income band; age coefficient .667, 95% CI .578–.755.

**Lab:** Fit OLS with HC3, inspect residual-versus-fitted and prediction range. Compare to an age-only model.

**Debrief:** Translate the estimate in exposures per week per decade, holding included covariates fixed.

**Formative feedback:**
- Interpret the age coefficient. — Each ten-year higher age is associated with about .67 more reported weekly exposures conditional on included covariates.
- Does HC3 remove confounding? — No, it addresses heteroskedasticity in estimated standard errors.
- Why inspect predictions outside 0–7? — OLS does not enforce the bounded response range; unsuitable predictions are a model limitation.

**Assessment:** 10 points: method 4, correct evidence 3, interpretation and limits 3. Provide feedback identifying one improvement and one strength.

## Week 07 — Logistic regression and validation

**Concept:** Logit models log odds. Exponentiate coefficients for odds ratios; predicted probabilities depend on baseline risk. Separate training and evaluation; assess discrimination and calibration.

**Worked example:** ANES age OR 1.63 per decade (95% CI 1.48–1.80); holdout AUC .755, Brier .180.

**Lab:** Reproduce stratified train/test split, calculate AUC, Brier and baseline Brier; construct calibration bins.

**Debrief:** Report ranking performance and probability quality; avoid equating odds with probabilities.

**Formative feedback:**
- Convert OR 1.63 at baseline probability .20 to new probability. — Odds .20/.80=.25; ×1.63=.4075; probability .4075/1.4075≈.290.
- What is AUC .755? — About 75.5% probability of ranking a randomly selected positive above a negative, with ties handled conventionally.
- Why avoid fitting the model on test rows? — Leakage biases the estimate of out-of-sample performance.

**Assessment:** 10 points: method 4, correct evidence 3, interpretation and limits 3. Provide feedback identifying one improvement and one strength.

## Week 08 — Experimental design and causal discipline

**Concept:** Define assignment, intervention, outcome and analysis population. Randomize at the correct unit, monitor adherence and spillover, preserve intent-to-treat.

**Worked example:** Synthetic assignment is balanced at 1,200 each, generated probabilities .24 and .30; observed difference 5.58 pp.

**Lab:** Design a follow-up experiment with an explicit primary outcome and power target; simulate repeated assignments and summarize sampling variability.

**Debrief:** Separate generated outcomes from real evidence; avoid outcome switching.

**Formative feedback:**
- What is ITT? — Compare outcomes according to original randomized assignment regardless of adherence.
- If treatment users share messages with controls, what assumption is threatened? — No interference between units.
- Why predefine the outcome? — Reduces selective reporting and preserves interpretability of inference.

**Assessment:** 10 points: method 4, correct evidence 3, interpretation and limits 3. Provide feedback identifying one improvement and one strength.

## Week 09 — Apache Spark and PySpark

**Concept:** DataFrames use schemas and lazy transformations; actions trigger computation. Partitioning, shuffle and plans matter at scale. Local mode is not enterprise deployment.

**Worked example:** Same 2,400 synthetic rows; Spark should reproduce counts 292 and 359 and 1,200 denominators.

**Lab:** Run src/spark_lab.py with Java and PySpark. Inspect explain output, compare groupBy and Spark SQL, write Parquet and reread.

**Debrief:** Present verification evidence and distinguish reference expectations from executed results.

**Formative feedback:**
- Which operation triggers work: select or count? — count is an action; select is a transformation.
- What causes a shuffle in groupBy? — Rows with the same key must be colocated for aggregation across partitions.
- Does local processing prove distributed performance? — No; cluster runtime, network, partitions, skew and scale differ.

**Assessment:** 10 points: method 4, correct evidence 3, interpretation and limits 3. Provide feedback identifying one improvement and one strength.

## Week 10 — SQL and distributed data processing

**Concept:** Grain and join cardinality govern correctness. Use CTEs, explicit denominators, null handling and reconciliation before optimizing.

**Worked example:** Compare pandas and SQLite group results. A duplicate key in a dimension can multiply joined records.

**Lab:** Write GROUP BY arm query and join to a two-row arm lookup; introduce duplicate lookup key and validate counts. Compare physical plans in Spark.

**Debrief:** Explain why exact reconciliation precedes performance claims.

**Formative feedback:**
- What does COUNT(*) count? — All rows, including rows with null values.
- What happens when each treatment row matches two lookup rows? — Treatment rows are duplicated; counts and sums may double.
- How verify a join? — Check key uniqueness, unmatched keys, expected cardinality, row counts and relevant sums.

**Assessment:** 10 points: method 4, correct evidence 3, interpretation and limits 3. Provide feedback identifying one improvement and one strength.

## Week 11 — Tableau and visual storytelling

**Concept:** Separate row-level measures from published aggregates. Define filters and denominator behavior. Avoid false precision; use accessible colors and explanatory labels.

**Worked example:** ANES age-band daily rate; ACS published group estimate and 90% MOE are separate sources.

**Lab:** Open CSVs in Tableau Desktop/Public, build age rate bar chart and ACS interval view. Compare values to reference HTML and export screenshot.

**Debrief:** Provide chart takeaway, source, date, scope and uncertainty. Do not claim Tableau validation until opened.

**Formative feedback:**
- What calculation gives ANES rate? — SUM([daily])/COUNT([id]) for a validated respondent-level source.
- Can ACS rates be summed across groups? — No; these are overlapping aggregate percentages, not additive observations.
- What must survive a filter? — Correct denominator, source label, and interpretation of the displayed group.

**Assessment:** 10 points: method 4, correct evidence 3, interpretation and limits 3. Provide feedback identifying one improvement and one strength.

## Week 12 — GitHub and reproducible research

**Concept:** A reproducible repo records dependencies, data source, commands, tests and versions. Commits document changes; CI validates a specified environment, not all systems.

**Worked example:** Reference repo has Python pipeline, notebook, inputs and local tests; Spark job is pending until run remotely.

**Lab:** Initialize a local Git repository in sample_capstone, commit, make a branch, edit README, run tests and record actual commit hash.

**Debrief:** Describe exactly what ran, which environment and what remains unverified.

**Formative feedback:**
- What belongs in README? — Purpose, provenance, setup, run commands, outputs, caveats and AI disclosure.
- Why not commit API credentials? — They can be exposed through history; keep secrets outside repository.
- Does a workflow YAML prove CI passed? — No; inspect actual run logs and status.

**Assessment:** 10 points: method 4, correct evidence 3, interpretation and limits 3. Provide feedback identifying one improvement and one strength.

## Week 13 — Translate evidence for stakeholders

**Concept:** Structure a brief as decision, result, uncertainty, recommendation, limitation. Audience affects language but not accuracy.

**Worked example:** ACS language gap 10.9 pp; 2021 limited-English-speaking household broadband 79.7% vs 90.6% other households.

**Lab:** Write 120 words for a public information director; propose multilingual offline and low-bandwidth alternatives plus a current validation plan.

**Debrief:** Never infer individual language proficiency, usage or causal barriers from group-level estimates.

**Formative feedback:**
- What is the language-group gap? — 90.6−79.7 = 10.9 pp.
- Why not say language causes broadband exclusion? — Observational group estimates cannot identify causal mechanisms.
- What action is appropriately cautious? — Test multilingual and offline channels with contemporary audience data before allocating resources.

**Assessment:** 10 points: method 4, correct evidence 3, interpretation and limits 3. Provide feedback identifying one improvement and one strength.

## Week 14 — Capstone presentation and portfolio defense

**Concept:** Integrate a decision question, provenance, QA, model, visualization, stakeholder recommendation, limitations, reproducibility and reflection.

**Worked example:** Sample capstone presents separate historical ANES, 2021 ACS aggregates and synthetic randomized evidence.

**Lab:** Submit repo, analysis notebook, accessible chart, executive brief and 5-minute defense. Run peer review against rubric and revise.

**Debrief:** Show technical evidence, explain one decision, and label any unexecuted external tools.

**Formative feedback:**
- What distinguishes the three cases? — Historical respondent observations; published survey aggregates; generated randomized fixture.
- What does a code defense assess? — Ability to explain implementation, checks and tradeoffs rather than merely present output.
- When should a capstone fail a reproducibility claim? — If commands cannot run, data or dependencies are missing, or execution evidence is fabricated.

**Assessment:** 10 points: method 4, correct evidence 3, interpretation and limits 3. Provide feedback identifying one improvement and one strength.
