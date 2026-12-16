# Prospective review protocol and simulated operations exercise
**Version 1.0 | December 15, 2026 | Independent AI-assisted training work sample.** This protocol is a proposed plan, not a registered or completed review. All 300 operations records are fictional. No database searches, paper retrieval or human dual screening were performed. The public-calendar dataset is a separate secondary analysis and is never merged with this review.

## Research question and decision
For K–12 students who receive supplemental mathematics tutoring, compared with usual instruction or an eligible active comparator, what is the association or effect on measured mathematics achievement at the end of the intervention? How are estimates sensitive to study design, methodological concerns and missing outcome information? A district research director considering a tutoring pilot needs a summary of magnitude, precision, applicability and evidence gaps, not a binary verdict.

## Eligibility (proposed)
| Domain | Include | Exclude |
|---|---|---|
| Population | K–12 pupils; separately extract grade band | Postsecondary/adult-only |
| Intervention | Defined supplementary mathematics tutoring | Curriculum-only or unrelated intervention |
| Comparator | Usual practice, waitlist or active comparator separately coded | No comparison group |
| Outcome | Quantitative mathematics achievement measured comparably across groups | Attitudes alone; other subjects |
| Design | Randomized or credible quasi-experimental group comparison | Cross-sectional only, qualitative-only, opinion |
| Time frame | 2008–2025, complete intervention endpoint | Ineligible year or outcome period |
| Language | English for pilot feasibility; record language exclusions | Non-English until translation resources available |
| Publication | Reports and articles; retain eligible grey literature | Duplicate reports (link, do not double-count) |

Define eligibility before extraction. Treat randomized and quasi-experimental results separately where appropriate. For an actual review, consider adjusted QED effects and cluster-corrected variance rather than calculate unadjusted group differences when that would discard design adjustments. Treat implementation and process evidence as complementary narrative evidence, not interchangeable with achievement effects.

## Search design (templates, not executed)
Search proposed ERIC, PsycINFO, Education Source, trial registries and government/grey literature; use citation chaining of eligible studies. A librarian should translate the syntax into each database and peer-review it. Example generic search string:
```
(tutor* OR "small group instruction" OR "supplemental instruction")
AND (math* OR numeracy OR algebra)
AND (student* OR school* OR K-12)
AND (random* OR comparison OR evaluat* OR quasi-experiment*)
```
Log database, platform, exact query, coverage dates, execution date/time, filters, record count and export filename. Preserve raw exports. Do not infer absence of evidence from the practice corpus.

## Screening and extraction operations
1. Preserve immutable source records, remove exact duplicates using canonical identifiers, then manually review near-duplicates. Maintain report-to-study linkage.
2. Calibrate two reviewers on a pilot set; refine definitions before formal screening. Independently screen titles/abstracts. Advance ambiguous records. Reconcile disagreement or escalate to a third reviewer.
3. Retrieve full text, record unavailable reports separately, review in duplicate, retain a single primary exclusion reason for each excluded report; retain detailed notes.
4. Extract citation, setting, population, design, comparator, sample flow, outcome/timepoint, adjusted or unadjusted effect, uncertainty, clustering and sample overlap, funding, and source page/table. Double extract effect fields; adjudicate against primary sources. Flag missing data and contact study authors if feasible.
5. For multiple outcomes, select a prespecified primary mathematics measure/end point, or model dependence with appropriate covariance/RVE. Avoid treating multiple reports, shared controls or repeated measures as independent.
6. Assess methodological quality in duplicate by design, then link judgments to extraction. Preserve reviewer rationale, disagreements and adjudication. Use a risk-of-bias or WWC standard appropriate to the actual design and protocol.

## Simulated training implementation
The fictional records use all four mock feeds, exact identifiers and a scripted truth key, including synthetic reviewer disagreements. No claim of real reviewer agreement is warranted. Full text is represented by scripted eligibility records, not PDFs. Adjudicated extraction fields reference invented packet IDs; these are not verifiable articles. Four eligible mock studies lack treatment means and remain in the narrative count, outside the quantitative analysis. The mock quality flag is a deterministic training rule, not an official judgment: higher concern if attrition >20%, absolute baseline imbalance >0.25 SD, unclear randomized assignment, unclear outcome comparability or potential confounding. Neither thresholds nor this composite constitute the WWC standards. Design-specific WWC review requires applying the handbook and study-review protocol, reviewing underlying documentation and training/calibration.

## Quantitative analysis plan
* Primary real-data benchmark: three-level REML for school-level standardized mean differences nested in districts. Use inverse covariance weighting, district and school random intercepts, assumed independent sampling errors. Compare conventional two-level REML and fixed-effect diagnostic; report confidence intervals and variance components. A normal approximate prediction interval for a new school in a new district illustrates heterogeneity, without accounting for uncertainty in variance component estimates.
* Mock tutoring data: one independent fictional effect per eligible study with complete inputs; approximate small-sample corrected standardized mean difference (Hedges g), sampling variance; REML summary. Compare randomized-only and lower-concern subsets, not formal causal tests of moderation. No inference about actual tutoring.
* Sensitivity: leave-one-district-out and simple t critical value using number of district clusters less one. The latter is a sensitivity calculation, **not** a cluster-robust variance estimator; provide optional R CR2 code for further review. Explore centered study year (per decade), not a causal moderator. Do not interpret funnel asymmetry as proof of publication bias; dependence and heterogeneity limit its use.
* Interpretation: assess magnitude, uncertainty, distribution of true effects, context and study limitations. No causal statements from the historical aggregate dataset without original designs and appraisal.

## Governance and change log
Before a real review, post a dated protocol in OSF or comparable registry, document amendments and decision rules, define roles and conflicts, track access and licenses, and obtain necessary approvals. Retain versioned data, code, logs and study-source links. The present lab was developed as one AI-assisted work sample; its protocol is retrospective to the simulation design and not preregistered.
