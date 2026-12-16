# Evidence quality, missing evidence, and interpretive limits
## Systematic Review, Evidence Synthesis & Meta-Analysis Lab 3.0
Independent, AI-assisted portfolio work sample prepared for Michael Farzinpour | December 15, 2026

**Purpose.** Demonstrate study-level extraction from published evidence, transparent quality assurance, quantitative synthesis and sensitivity analysis, and communication of what the evidence supports. This work is not an AIR commission, a new independent systematic review, a WWC certification, or an evaluation of actual students.

### 1. Bounded real-source evidence extraction
The 2021 What Works Clearinghouse (WWC) practice guide *Assisting Students Struggling with Mathematics: Intervention in the Elementary Grades*, Recommendation 6, provides a finite source corpus. [Official guide, WWC 2021006](https://ies.ed.gov/ncee/wwc/Docs/PracticeGuide/WWC2021006-Math-PG.pdf), Appendix C, Table C.14, printed pp. 122–129 (PDF pages 129–136, one-indexed); comparison to Table C.13 and accompanying narrative. This is a secondary evidence-map extraction, not a new search or original primary-report appraisal.

**Workflow.** Define the corpus as every Table C.14 row, assign stable study and domain identifiers, capture page pointers, design, source rating, maximum participant count, grade, duration, concise contrast and source-reported posttest domain effects; preserve the source's significance marker separately. Verify internal identifiers and count matches against Table C.13. Source wording for outcome labels is retained; contrast descriptions paraphrase the source. Source ratings are historical guide judgments, never lab-generated judgments. Per-row effect variances were not provided, so the field is blank. For multiple measures within one domain, the guide supplies a domain average rather than individual study outcomes. Same-study outcomes and potentially overlapping samples are not independent.

**Results.** All 27 study rows, 56 study-domain entries and nine domains were captured. All nine domain k counts agree with the guide's summary. These comprise 25 individually labeled RCT rows, one cluster RCT and one cluster QED; source labels: 21 without reservations, six with reservations. The guide narrative reports 4,336 students and 403 schools. The extracted maximum-N column sums to 4,331 (five fewer). Sample sizes in the guide may vary by outcome; max N is not outcome-specific N or verified unique participants. Resolve the discrepancy against the underlying source before numerical reuse; do not replace either number or infer its cause. The page and domain count reconciliations are checks of structure and coverage, not independent row-by-row verification.

| Domain | Extracted / published k | Published average | Published 95% CI |
|---|---:|---:|---|
| Algebra | 3 / 3 | .55 | .29, .81 |
| Counting | 2 / 2 | .27 | .04, .49 |
| General mathematics | 5 / 5 | .35 | .24, .47 |
| Rational computation | 9 / 9 | 1.55 | 1.42, 1.67 |
| Rational knowledge | 9 / 9 | .57 | .46, .68 |
| Rational magnitude | 8 / 8 | .97 | .86, 1.09 |
| Whole computation | 16 / 16 | .64 | .54, .74 |
| Whole knowledge | 1 / 1 | .09 | Not reported |
| Whole magnitude | 3 / 3 | .26 | .11, .41 |

These are **published aggregates**, not independently recomputed inverse-variance estimates. The outcome table includes descriptive unweighted medians and ranges solely for audit. The fluency components are embedded within varied multicomponent interventions; these contrasts are not estimates of an isolated timed-activity mechanism. A domain with a larger published average is not necessarily a more effective intervention, because samples, outcomes, measures and interventions differ. No cross-domain pooling or significance vote-counting.

**Audit files:** data/wwc_rec6_studies.csv; data/wwc_rec6_domain_effects.csv; outputs/v3/wwc_rec6_domain_reconciliation.csv; outputs/v3/wwc_rec6_page_audit.csv. AI-assisted extraction; independent human verification of every study row and entry is pending. See pending review template.

### 2. Historical writing-to-learn: missing evidence and robustness
Separate from the guide, the 48-effect Bangert-Drowns et al. (2004) dataset is used for method demonstration. All original outcomes and variances remain unchanged. Version 2 fitted REML via bounded likelihood optimization; Version 3 independently calculates the REML variance-component score and solves for its root (boundary zero if score at zero is nonpositive). This alternate Python formulation recovers mean .221929 and tau² .049939, matching V2 within 1e-7. Modified HKSJ uses a t critical value and max(1, residual scale), yielding a 95% CI [.1223, .3216]. The analysis assumes underlying effect independence, except proxy deletion sensitivity; sample overlap remains unverified.

**Small-study effects.** Classic Egger regression, unweighted OLS of effect/SE on 1/SE, yields intercept 1.310 (SE .484; 95% CI [.336, 2.283]; nominal p=.0095, df=46). This suggests an association between precision and standardized effects under model assumptions. SMD and its estimated SE can be mechanically dependent; heterogeneity, sample dependence, and outcome selection may produce asymmetry. Do not equate this result with publication bias or treat the intercept as a bias-corrected mean.

**Stress test (illustrative, not recovered evidence).** Cross 9 added counts (0, 5, 10, 20, 30, 40, 60, 80, 100) with assumed missing SMD values (0, -.10, -.20), giving 27 scenarios, including three identical no-addition baseline rows. Assign every hypothetical entry variance .0605 (median observed sampling variance); refit REML and modified HKSJ. First tested grid point with interval including zero: 30 added effects at -.20; 60 at -.10; no tested null-only scenario crosses zero up to 100. These are grid-specific results, not exact tipping points, empirical missing-study counts, a selection model, or a publication-bias correction. Identical hypothetical effects understate diversity in conceivable missing evidence; other variance and effect distributions can change the results.

**Influence and missing moderators.** Delete each of the 45 author-year proxy groups in turn, refitting on remaining effects: means .20035–.23244. Group labels are not confirmed shared samples. For two missing duration values, compare complete-case slope to scenarios setting both to observed minimum, median, or maximum weeks; slopes range .01246–.01538 SMD/week. No actual missing value is identified or changed; relationship is observational across studies, not causal. See corresponding CSV outputs.

**Decision implications.** The historical mean is positive under the examined models but heterogeneity, small-study association and hypothetical missing evidence qualify interpretation. Prioritize comprehensive searching, protocols, unpublished evidence, documented sample overlap, and sensitivity analysis before supporting implementation decisions. Do not privilege statistical significance over substantive relevance, precision, contextual applicability or design quality.

### 3. Quality and delivery
32 additional executed V3 checks; 93 aggregate checks across V1–V3. Checks include table counts, link integrity, missing variance, distribution of WWC source ratings, independent REML formulation, residual score, scenario completeness, proxy deletion and moderator missingness. A passing script is not evidence of exhaustive review, correctness of all source-entered values, or independent researcher validation.
- V2 web retrieval map (25 hits; three accessible study pages; six unresolved) retained as separate evidence track.
- 56 calendar and 48 writing benchmark effects modeled separately, as before. Synthetic 300-record simulation retained separately.
- R source scripts included; R environment unavailable and R execution pending. Node mock-DOM filter and export dispatch tests executed, not full browser-render or real-download verification.
- Human verification tasks: compare all study and effect rows to source, resolve five-N discrepancy, double extract full reports, confirm source designs and variance estimates, review appropriateness of missing-effect scenarios, independently rerun Python and R, and document modifications before personal professional attribution.

### 4. Methods and sources
- WWC (2021), *Assisting Students Struggling with Mathematics: Intervention in the Elementary Grades*, WWC 2021006, Appendix C Tables C.13 and C.14. https://ies.ed.gov/ncee/wwc/Docs/PracticeGuide/WWC2021006-Math-PG.pdf (accessed December 15, 2026).
- Bangert-Drowns, Hurley & Wilkinson (2004), *Review of Educational Research* 74(1), 29–58. https://doi.org/10.3102/00346543074001029. Dataset source and references in V2_SOURCE_NOTES.md.
- Egger et al. (1997), *BMJ* 315, 629–634. https://doi.org/10.1136/bmj.315.7109.629. Exploratory small-study association, not method validation for correlated standardized effects.
- Cochrane Handbook, Chapters 10 and 13: https://training.cochrane.org/handbook/current/chapter-10 and https://training.cochrane.org/handbook/current/chapter-13. See prior source notes for other benchmarks.
