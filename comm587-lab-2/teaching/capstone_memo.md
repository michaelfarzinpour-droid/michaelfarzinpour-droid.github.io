# Sample capstone | Historical news exposure and message testing

**Audience:** Fictional newsroom analytics lead. **Decision:** What can the team responsibly learn from historical news exposure, and how could it validate a message-format hypothesis?

**Finding:** In the 944-record 1996 ANES teaching subset, 288 respondents (30.51%) reported seven TV news exposures per week. The age-band proportions were 14.35%, 24.70% and 51.70%. Adjusting for college education and ordinal income bands, each additional decade of age was associated with an estimated 0.67 additional exposures per week (HC3 95% CI 0.58–0.76). The logistic model estimated an odds ratio of 1.63 per decade (95% CI 1.48–1.80), and holdout AUC was .755. An odds ratio is not a probability ratio. Neither model establishes cause; the bounded count outcome and simplified covariates merit further diagnostics.

**Design illustration:** A separately generated synthetic randomized test showed 24.33% versus 29.92% conversion, a 5.58-point difference (approximate 95% CI 2.03–9.13; two-sided p=.0021). This is an intentionally simulated outcome, not observed conversion or evidence for adopting a message. In a real test, preregister a practical threshold, allocation, eligibility, outcome window and analysis; verify randomization, missing outcomes and interference.

**Action:** Commission contemporary, appropriately sampled research before making current audience decisions. Use the hypothetical experiment as a template for a controlled test, not as a business case. The historical subset lacks design weights and may be selected; reported uncertainty is simple-sample/model-based and not population inference. Historical TV exposure is not modern digital engagement.

**Reproducibility:** Python and SQLite reference analysis executed; Tableau build instructions and Spark code supplied but not executed in their native environments. AI-assisted independent teaching sample, not USC course material.
