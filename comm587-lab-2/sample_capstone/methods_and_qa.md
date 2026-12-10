# Method and QA audit

- ANES: 944 rows; generated unique ID, valid exposure range; unweighted descriptive comparisons, Wilson intervals, HC3 OLS and logistic regression with stratified holdout. Not causal.
- ACS: 17 selected aggregate rows, manually verified with source table image; published 90% MOE; descriptive gaps only.
- Simulation: 2,400 rows, balanced assignment, binary outcome, SQLite/pandas rate reconciliation; two-proportion test and approximate difference interval.
- Reproduction: record command, environment, exit status, artifact hash and actual Git commit. Do not claim remote CI or Tableau execution.

**Oral defense:** Explain why odds ratio is not a probability ratio; identify why the ACS population estimate is not the sample size; show how a duplicate key would change a join.
