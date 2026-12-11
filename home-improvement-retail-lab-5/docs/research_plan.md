# Home Improvement Retail, Customer Insights & Market Intelligence Lab 5.0
## Strategic learning plan | fictional retailer | December 2026
Independent AI-assisted portfolio simulation; not commissioned by Lowe’s or any retailer. No actual customer, proprietary or licensed syndicated data. The public market series is explicitly separate.

**Decision:** Should a fictional home-improvement retailer prioritize reliable stock promises and pickup over blanket price reductions? Decide on a limited test, not a national rollout.

| Decision owner | Learning question | Approach | Deliverable | Decision gate |
|---|---|---|---|---|
| Pro business | Where is project spend leaking? | Segment survey, interview Pro customers, covered-market share | Pro opportunity brief | Confirm category and location concentration with internal data |
| Merchandising | Is pricing or availability the bottleneck? | MaxDiff, paired conjoint, monadic price experiment | Assortment and pricing test plan | Validate margin and inventory before investment |
| Fulfillment | Can accurate stock and ready notifications help? | Journey mapping, individual-level randomized pilot | Conversion and refund readout | ≥2 pp lower CI bound, refund upper bound <1 pp, positive incremental contribution |
| Loyalty | Which customers repeat? | Survey + CRM + transaction linkage, held-out model | Risk stratification brief | Validate out of time; no individual targeting yet |
| Digital | Where do site/app customers face friction? | Survey channel cuts, digital signals, qualitative follow-up | Digital backlog | Confirm instrumentation and actual path abandonment |

## 12-week operating plan
| Week | Work | Accountable | Acceptance |
|---|---|---|---|
| 1 | Stakeholder intake, definitions, decision deadlines | Insights lead | Decision brief signed |
| 2 | RFP, vendor scoring, privacy review | Insights + procurement | SOW approved |
| 3 | Questionnaire, discussion guide, analytic plan | Insights | Stakeholder and methods review |
| 4 | Programming, mobile/branch QA, soft launch | Supplier | 50 soft-launch records reviewed |
| 5–6 | Fieldwork, quota pacing, interviews | Supplier/insights | Daily quality report, no unresolved critical issues |
| 7 | Reconcile IDs, adjudicate quality, freeze sample | Analyst | Audit log and data dictionary |
| 8 | Crosstabs, driver model, pricing/choice work | Analyst | Reproducible output, reviewer sign-off |
| 9 | Triangulate public, fictional panel and survey evidence | Insights | Evidence matrix with caveats |
| 10 | Pilot design and commercial economics | Fulfillment/finance | Randomization and guardrails approved |
| 11 | Executive readout and decision workshop | Insights lead | Clear owners and open questions |
| 12 | Follow-up decision log and reporting cadence | Insights lead | Pilot owner and next review scheduled |

## Sampling and analysis plan
Target fictional U.S. adults 18+ who shopped a home-improvement category in the past 90 days; classify based on primary project role. Oversample Pro and DIFM for analysis; 1,500 DIY, 1,200 Pro, 900 DIFM valid records. Illustrative population shares 55/30/15 are assumptions, not externally estimated weights. Use segment weights target proportion/sample proportion for weighted satisfaction. Do not weight pilot outcomes; random assignment defines ITT. Report unweighted Wilson 95% intervals beside unweighted proportions, not the weighted estimate. Suppress cuts below n=30; n=30–99 caution. Nonprobability design and simulation mean intervals are illustrative, not population inference.

Predeclare stock certainty and fulfillment as first-pass priorities; other comparisons exploratory. Adjusted satisfaction logistic regression controls the other ratings and segment; report OR and 95% Wald CI, not causal effects. Repeat model uses survey-time predictors, stratified 70/30 holdout, AUC and Brier vs prevalence-only baseline; future temporal validation is required. Pilot primary purchase completion per randomized eligible user; independent refund flag per assigned user (not conditional on purchase); monitor per-arm n, balance, contamination, missing outcomes and safety. Use difference in proportions with normal CI. The fictional pilot is not a real intervention. For a proposed real test, fix sample before launch; 3,000/arm at 28% baseline yields ~3.3 pp detectable absolute lift at 80% power, two-sided 5% (normal approximation); clustering and multiple arms change requirements.

Pricing: randomized single-offer monadic stated intent at five prices, 240 per arm; compare price × intent as gross revenue proxy, not profit. Conjoint: 400 fictional respondents, six paired choices each; difference-coded logistic model, no intercept; exploratory estimates with respondent-cluster uncertainty computed in upgrade.py with Holm adjustment. MaxDiff: 300 respondents × six tasks, four attributes each; best-minus-worst divided by exposure, descriptive rather than hierarchical Bayes. Qualitative: 120 scripted excerpts with reference and simulated second label; report simple agreement and Cohen’s kappa, no claim of human intercoder validation.

Data governance: synthetic IDs only; real implementation requires consent, purpose limitation, access control, retention limits, supplier DPA, opt-out and documented suppression. Never link aggregate national sales to individual customer records. Licensed syndicated panel would need contract, coverage, weighting and permitted-use checks before ingestion.
