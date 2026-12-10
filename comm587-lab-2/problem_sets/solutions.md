# Instructor solution key | 42 questions

## Week 01 — Question, estimand and audience
1. **What is the unit in the ANES extract?** One historical respondent; generated IDs identify rows, not people outside the extract.
2. **Calculate the daily-exposure percentage.** 288 / 944 × 100 = 30.51%.
3. **Rewrite “age causes news consumption.”** In this 1996 unweighted teaching subset, older respondents reported more frequent TV news; the association does not establish causation.

## Week 02 — Data provenance, ethics and quality
1. **Why keep the raw copy?** Auditability and reproducibility; corrections should be traceable.
2. **Which three checks detect injected errors?** ID uniqueness, age null check, TVnews range check.
3. **Can ANES rows be joined to ACS subgroup totals by age?** No individual-level linkage exists; aggregation level, year and age bands differ.

## Week 03 — Exploration and visual reasoning
1. **Calculate the rates for 18–34 and 55+.** 14.35% and 51.70%.
2. **Calculate the difference in percentage points.** 37.35 percentage points, rounded.
3. **Why not compare just 34 vs 152?** Group sizes differ; counts alone mix prevalence with group size.

## Week 04 — Sampling and uncertainty
1. **What is the published 90% interval for 65+?** 80.6%–80.8% (rounded).
2. **Compute the descriptive age gap.** 95.4 − 80.7 = 14.7 pp.
3. **Why not use 34,280,000 as sample n?** It is a survey-weighted estimated household population, not the underlying sample; design-based uncertainty is published separately.

## Week 05 — Testing, effect size and decision thresholds
1. **Calculate absolute lift.** 67/1,200 = 5.58 pp.
2. **Does p=.00210 imply a 99.79% chance of improvement?** No; p is a tail probability under the null and assumptions.
3. **Is every value in the 95% CI above 3 pp?** No. 2.03–9.13 pp includes effects below 3 pp.

## Week 06 — Correlation and multiple regression
1. **Interpret the age coefficient.** Each ten-year higher age is associated with about .67 more reported weekly exposures conditional on included covariates.
2. **Does HC3 remove confounding?** No, it addresses heteroskedasticity in estimated standard errors.
3. **Why inspect predictions outside 0–7?** OLS does not enforce the bounded response range; unsuitable predictions are a model limitation.

## Week 07 — Logistic regression and validation
1. **Convert OR 1.63 at baseline probability .20 to new probability.** Odds .20/.80=.25; ×1.63=.4075; probability .4075/1.4075≈.290.
2. **What is AUC .755?** About 75.5% probability of ranking a randomly selected positive above a negative, with ties handled conventionally.
3. **Why avoid fitting the model on test rows?** Leakage biases the estimate of out-of-sample performance.

## Week 08 — Experimental design and causal discipline
1. **What is ITT?** Compare outcomes according to original randomized assignment regardless of adherence.
2. **If treatment users share messages with controls, what assumption is threatened?** No interference between units.
3. **Why predefine the outcome?** Reduces selective reporting and preserves interpretability of inference.

## Week 09 — Apache Spark and PySpark
1. **Which operation triggers work: select or count?** count is an action; select is a transformation.
2. **What causes a shuffle in groupBy?** Rows with the same key must be colocated for aggregation across partitions.
3. **Does local processing prove distributed performance?** No; cluster runtime, network, partitions, skew and scale differ.

## Week 10 — SQL and distributed data processing
1. **What does COUNT(*) count?** All rows, including rows with null values.
2. **What happens when each treatment row matches two lookup rows?** Treatment rows are duplicated; counts and sums may double.
3. **How verify a join?** Check key uniqueness, unmatched keys, expected cardinality, row counts and relevant sums.

## Week 11 — Tableau and visual storytelling
1. **What calculation gives ANES rate?** SUM([daily])/COUNT([id]) for a validated respondent-level source.
2. **Can ACS rates be summed across groups?** No; these are overlapping aggregate percentages, not additive observations.
3. **What must survive a filter?** Correct denominator, source label, and interpretation of the displayed group.

## Week 12 — GitHub and reproducible research
1. **What belongs in README?** Purpose, provenance, setup, run commands, outputs, caveats and AI disclosure.
2. **Why not commit API credentials?** They can be exposed through history; keep secrets outside repository.
3. **Does a workflow YAML prove CI passed?** No; inspect actual run logs and status.

## Week 13 — Translate evidence for stakeholders
1. **What is the language-group gap?** 90.6−79.7 = 10.9 pp.
2. **Why not say language causes broadband exclusion?** Observational group estimates cannot identify causal mechanisms.
3. **What action is appropriately cautious?** Test multilingual and offline channels with contemporary audience data before allocating resources.

## Week 14 — Capstone presentation and portfolio defense
1. **What distinguishes the three cases?** Historical respondent observations; published survey aggregates; generated randomized fixture.
2. **What does a code defense assess?** Ability to explain implementation, checks and tradeoffs rather than merely present output.
3. **When should a capstone fail a reproducibility claim?** If commands cannot run, data or dependencies are missing, or execution evidence is fabricated.