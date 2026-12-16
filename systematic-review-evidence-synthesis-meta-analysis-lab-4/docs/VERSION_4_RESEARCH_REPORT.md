# First-grade arithmetic interventions: bounded primary-report evidence synthesis
Systematic Review, Evidence Synthesis & Meta-Analysis Lab 4.0 | December 15, 2026 Pacific | Independent AI-assisted portfolio work sample prepared for Michael Farzinpour.

## Decision question and review boundary
Among first-grade students at risk for mathematics difficulty, what do accessible individually randomized studies in a defined published evidence frame suggest about tutor-led mathematics intervention including fluency-building practice versus usual instruction on immediate simple arithmetic performance?

The work sample operationalizes screening, primary-report retrieval, extraction, study-family deduplication, methodological appraisal, adjusted-effect synthesis, sensitivity analysis and reporting. **This is a bounded secondary-frame review with original AI-assisted primary-report extraction, not an exhaustive or registered systematic review.** Its frame is all 27 study rows in Recommendation 6, Table C.14 of the 2021 WWC elementary mathematics practice guide. The lab selected this narrower question; no formal preregistration or independently blinded design process occurred. Use its results to examine research procedures, not to recommend a schoolwide intervention.

## Screening and retrieval
Eligibility: grade 1; students with math difficulties or risk; individual randomization; supplemental tutor-led intervention with fluency-oriented practice; usual-instruction control; postintervention direct arithmetic measure. For multi-arm trials, retain the contrast in the guide supporting Recommendation 6: speeded tutoring vs at-risk control (2013), number-knowledge intervention vs at-risk control (2019 guide manuscript/2021 publication). Other active arms and lower-risk nonrandom comparison groups are not treated as independent evidence. Use one adjusted direct arithmetic effect per apparent study family. Broader mathematics procedures and nonspeeded-arm estimates are deliberately separate sensitivity estimands.

Screened all 27 guide rows; 19 excluded by grade. Among eight grade-one candidates, three were excluded (digital-only intervention, active spelling comparator/digital delivery, cluster randomization); three contributed numerically extractable direct arithmetic outcomes; two could not be resolved from the available primary full text. Fuchs et al. (2005) and Powell & Driver (2015) are plausible eligible studies, but no study-level effects were imputed. They may change the observed pattern. Fien et al. (2016) original paper explicitly describes a digitally based intervention and is excluded by the tutor-led rule. Targeted web lookup, citation identity searches and primary-report table opens were performed on December 15, 2026. Record disposition and actual access status in data/v4_primary_screening.csv. Targeted retrieval phrases and outcomes in data/v4_retrieval_log.csv. These are known-item retrieval searches, not an exhaustive bibliographic search.

### Study-family resolution
Fuchs, Fuchs & Gilbert (2019) explicitly says its data are a reanalysis of Fuchs, Geary, et al. (2013). The original article describes 591 at-risk analyzed students; the related report expands the reported analytic sample to 608 (its narrative/table group counts; abstract uses a different count). Do not count these as separate trials; the alternate raw sensitivity substitutes the newer speeded/control rows for the original. The WWC's Fuchs, Seethaler et al. (2019) citation is a manuscript with title *Schema-Based Word-Problem Intervention with and without Embedded Language Comprehension Instruction*; the final journal publication is Fuchs et al. (2021), DOI 10.1037/edu0000467. The number-knowledge arm and risk-matched control are used; other word-problem arms are excluded. This trial has a different intervention design and sample structure from Fuchs (2013), but participant overlap between trials by the same research group has not been definitively ruled out. Leave-one-family-out results therefore matter.

## Extraction and quantitative methods
See data/v4_adjusted_extraction.csv (original table-derived fields), outputs/v4/adjusted_effects.csv (derived fields), and source pointers in every row. A separate raw posttest file includes group means, SDs and Ns for all raw sensitivity inputs. The primary outcome-selection hierarchy prefers directly timed arithmetic (not broader standardized mathematics, number knowledge, or word problems), posttest adjusted effects in the article, and the contrast already chosen by the guide. The one-pass extraction was AI assisted; human adjudication remains pending. The rotated table in Bryant made unadjusted direct arithmetic means/SDs unreliable to extract, so the adjusted direct arithmetic effect is used; SAT-10 Mathematics Procedures raw values are included only for the broader-outcome sensitivity.

| Family | Primary outcome | Treatment / control N | Source adjusted ES | Source test | Derived approximate adjusted SMD |
|---|---|---:|---:|---:|---:|
| Bryant (2011) | TEMI-PM addition/subtraction combinations | 139 / 64 | .55 Hedges g | F=16.34 | .550 |
| Fuchs, Geary (2013) | Simple Arithmetic | 195 / 206 | .87 adjusted d | t=8.94 | .868 |
| Fuchs, Seethaler (2021) | Arithmetic Combinations | 92 / 104 | .59 Hedges g | B=7.419, SE=1.528 | .590 |

Source locations: Bryant (2011) Table 5 pp. 17–18 (OCR, requires second verification); Fuchs (2013) Tables 3–5 pp. 67–69; Fuchs (2021) author's 2019 manuscript Tables 1 and 3 (Arithmetic, NK versus control). N is the tabulated contrast N, not separately confirmed outcome-specific denominator or unique participants across trials. Sum of 800 contrast Ns is descriptive only.

**Approximate standardized sampling variance.** Bryant's contrast uses the one-numerator-df test F, so |t|=sqrt(F); Fuchs 2013 uses reported t; Fuchs 2021 uses |B/SE| from the multilevel model. Treat the pooled SD in the reported standardization as fixed, and approximate SE(SMD)=|SMD|/|t|. The reported d in Fuchs 2013 is scaled by the gamma-function Hedges J correction using arm-total df (an approximation for an adjusted multilevel estimand); source-reported Hedges g values are not corrected again. The method preserves reported model-based test information, but does not fully propagate denominator estimation, rounding, uncertainty in design effects, or unknown covariance. No fabricated individual observations. Sensitivity inflates variances 1.25, 1.5 and 2 times; these are scenario multipliers, not estimated design effects.

**Raw alternate estimand.** From arm Ns, means, and SDs calculate pooled within-group SD, d=(M_t-M_c)/SD_pooled; g=J*d, with approximate large-sample variance J²[(n_t+n_c)/(n_t*n_c)+d²/(2(n_t+n_c))]. These raw results assume independent arm sampling, do not reflect baseline adjustment and clustering, and are never mixed with adjusted effects as interchangeable estimates. The raw 2019 related report serves as a replacement for 2013, never an addition.

**Synthesis.** Inverse-variance common-effect and intercept-only REML random-effects fits; REML score-root and profile likelihood objective independently implemented and compared. Normal intervals and modified Hartung-Knapp-Sidik-Jonkman (t critical value with residual scale floored at 1) calculated. I² based on conventional Q is descriptive and unstable at k=3. The three study families are treated as independent for the illustrative analysis; this assumption requires confirmation. No publication-bias test or moderator regression on this tiny corpus; no prediction interval recommended. Inference is conditional on approximate variances, source selection and study independence.

## Results and interpretation
Three adjusted arithmetic contrasts (800 summed contrast N, not an independently validated unique N) gave REML adjusted SMD 0.685, normal CI [0.477, 0.893], modified HKSJ 95% CI [0.229, 1.141], tau² 0.01990 and descriptive I² 60.1%. Common-effect mean 0.710 (normal CI [0.580, 0.840]). The initial positive average should not be confused with a comprehensive evidence estimate, an isolated timed-practice effect, or a policy threshold.

| Specification | k | Mean | Modified HKSJ 95% CI |
|---|---:|---:|---|
| Adjusted direct arithmetic | 3 | .685 | .229, 1.141 |
| Variances doubled (hypothetical) | 3 | .699 | .224, 1.173 |
| Omit Bryant | 2 | .739 | -1.026, 2.503 |
| Omit Fuchs 2013 | 2 | .572 | -.579, 1.724 |
| Omit Fuchs 2021 | 2 | .723 | -1.291, 2.738 |
| Nonspeeded replaces speeded | 3 | .493 | .183, .803 |
| Broader Bryant SAT-10 replaces direct arithmetic | 3 | .568 | -.233, 1.368 |
| Raw direct arithmetic | 2 | .790 | -.566, 2.146 |
| Raw direct (2019 same-family substitution) | 2 | .786 | -.486, 2.059 |
| Raw expanded, broader Bryant computation | 3 | .600 | -.211, 1.411 |

All three leave-one-family-out intervals cross zero; k=2 means t with 1 df, so these broad intervals are expected. The nonspeeded and broad-outcome sensitivities address different comparison/outcome definitions, not competing models for an identical estimand. Replacing the raw 2013 subset with the same-family 2019 reanalysis changes the estimate modestly, while keeping two families. Sensitivity cannot resolve potentially selective access, study-family dependence, or unknown variance denominators. No inference about duration, subgroup effects or transfer to math reasoning. Consider only the bounded, historic sample.

## Methodological appraisal and source discrepancies
AI-assisted structured notes, not independent risk-of-bias assessments or new official WWC ratings. All source guide ratings were transcribed in V3; no new ratings were assigned. Allocation, missingness, clustering, measurement and reporting concerns captured in data/v4_methodological_appraisal.csv.
- Bryant: paper states 224 assigned (151, 73) and 204 final (139, 65), but reports 21 moves and group losses of 12 and 9. Arithmetic implies 20 overall and 8 comparison losses from the printed assignment/final counts; Table 5 uses 203 analyzed. Retain source numbers, not an adjudicated correction. Primary F statistic and rounded ES from OCR; confirm table transcription visually.
- Fuchs, Geary: 648 at-risk entrants, 57 moved, 591 in original analysis; 195 and 206 in selected contrast. Nonrandom comparison group not used. Model accounts for classroom and baseline interaction.
- Fuchs, Seethaler: manuscript reports 417 at-risk sampled and 25 moves but 391 final rather than 392; selected groups sum to 196. Do not infer cause. Manuscript confirms classroom and school adjustment; reported school and classroom arithmetic ICCs .062 and .022, respectively. These are not blindly used as design effects for individually randomized within-class contrasts.
- Denominator rounding, arm Ns versus outcome-specific Ns, and publication version discrepancies are genuine unresolved limitations. Two-source review worksheet contains pending human checks only.

## Decision and next steps
The three accessible primary reports give encouraging immediate direct-arithmetic results under the chosen contrast definition. The small study count, uncertain variance reconstruction, heterogeneity, incomplete retrieval and potential overlap qualify that inference. Before recommending implementation: conduct a registered, comprehensive search including unpublished evaluations; obtain unlocated reports, independently reconcile full text and outcome-level denominators, use design-appropriate adjusted variances, check trial overlap and selective reporting, and adjudicate extraction and eligibility. The value of this work sample is the documented workflow and interpretive restraint.

## Reproducibility and status
24 V4 executable checks, 117 total across V1–V4. Python calculations and Node DOM logic test executed; PDF rendered and checked before delivery. R companion provides independent future execution; no installed R environment was found, so results are **not** R-verified. Real browser layout/download execution remains pending. Prior 56 calendar effects, 48 writing-to-learn effects, 27 guide study rows, 56 guide-domain effects and 300 synthetic training records remain distinct. Prior V2 six unresolved web candidates and V3 guide global sample-size discrepancy remain unresolved. No AIR commission, affiliation, certification, independently completed human dual screening or publication. The original build was local; this Version 4.0 directory is the GitHub portfolio release.

## References and retrieval locations
- What Works Clearinghouse (2021). *Assisting Students Struggling with Mathematics: Intervention in the Elementary Grades* (WWC 2021006), Table C.14. https://ies.ed.gov/ncee/wwc/Docs/PracticeGuide/WWC2021006-Math-PG.pdf
- Bryant et al. (2011). *Early Numeracy Intervention Program for First-Grade Students With Mathematics Difficulties*. Exceptional Children, 78(1), 7–23. https://doi.org/10.1177/001440291107800101. Primary: https://meadowscenter.org/wp-content/uploads/2022/04/Bryant-et-al-2011-IES_early-numeracy-EC1.pdf
- Fuchs, Geary, et al. (2013). *Effects of First-Grade Number Knowledge Tutoring With Contrasting Forms of Practice*. Journal of Educational Psychology, 105(1), 58–77. https://doi.org/10.1037/a0030127. Primary mirror: https://missstorbeckintegratedmathandlit.weebly.com/uploads/1/9/7/5/19756131/article_one.pdf
- Fuchs, Seethaler, et al. (2021). *Closing the Word-Problem Achievement Gap in First Grade: Schema-Based Word-Problem Intervention with Embedded Language Comprehension Instruction*. JEP 113(1), 86–103. https://doi.org/10.1037/edu0000467. Corresponding manuscript: https://frg.vuspedsites.org/wp-content/uploads/2019/05/Schema-Based-Word-Problem-Intervention-WithandWithout-Embedded-Instruction.pdf
- Fuchs, Fuchs & Gilbert (2019). *Does the Severity of Students' Pre-Intervention Math Deficits Affect Responsiveness to Generally Effective First-Grade Intervention?* Exceptional Children 85(2), 147–162. https://doi.org/10.1177/0014402918782628; https://files.eric.ed.gov/fulltext/ED591535.pdf (same-family reanalysis).
- Fien et al. (2016). *An Examination of the Promise of the NumberShire Level 1 Gaming Intervention for Improving Student Mathematics Outcomes*. https://doi.org/10.1080/19345747.2015.1119229; https://files.eric.ed.gov/fulltext/ED576652.pdf (digital intervention exclusion).
- Fuchs et al. (2005). https://doi.org/10.1037/0022-0663.97.3.493 (pending primary table).
- Powell & Driver (2015). https://doi.org/10.1177/0731948714564574 (publisher restricted; pending primary table).
- Cochrane Handbook, Chapter 10 (synthesis): https://training.cochrane.org/handbook/current/chapter-10. Earlier lab methodological sources in V2/V3 reports.
