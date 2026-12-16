# Data dictionary and provenance
**Public benchmark:** `data/public_school_calendar.csv` transcribes the 56 numeric observations displayed by the metadat package documentation for `dat.konstantopoulos2011`, attributed to Konstantopoulos (2011), itself using a subset of calendar studies related to Cooper et al. (2003). Documentation: https://wviechtb.github.io/metadat/reference/dat.konstantopoulos2011.html . Source values were checked for counts, IDs, range and model benchmarks. No primary-report reconstruction, search, extraction or quality appraisal was undertaken. The dataset concerns historical achievement estimates (1976–2000); it is not contemporary evidence.
- district: district identifier; school: within-district school identifier; study: unique effect/study identifier; year: study year.
- yi: standardized mean difference; positive favors modified calendar; vi: sampling variance, not standard error. No raw group means, study design, participant-level information, or bias ratings supplied.

**Synthetic mock corpus** (generated with seed 20261215; entirely invented, no citations or underlying papers):
- mock_search_records.csv: record_id (unique occurrence), canonical_id (fictional record), source (mock feed), title, year, duplicate, duplicate_of, provenance. Duplicate imports resolve to original record ID.
- mock_title_abstract.csv and mock_full_text.csv: canonical_id, reviewer_a/b (scripted Include/Exclude), disagreement, adjudicated, reason, adjudicator. Full-text file is a simulated decision log only.
- mock_extraction.csv: one row per eligible mock study, design, group n/mean/SD, quality_flag, extraction_status, source_pointer (fictional), provenance. Missing treatment mean signifies no numeric estimate.
- mock_extraction_dual.csv: canonical_id, field, scripted reviewer A and B values, discrepancy flag, canonical adjudicated value, rule. Missing stays missing.
- mock_quality_appraisal.csv: design, assignment, overall_attrition (proportion), abs_baseline_smd (absolute standardized difference), outcome_comparability, confounding_flag, training_flag, official_wwc_rating (always Not assessed).
- outputs/mock_effects.csv: extracted inputs with yi (approximate Hedges g), vi (sampling variance), lo/hi normal sampling CI. No real effects.
- outputs/public_effects_intervals.csv: public rows and computed se/lo/hi.
- outputs/public_leave_one_district.csv: each excluded district, remaining n, nested REML pooled estimate and normal confidence interval, convergence.
- outputs/public_district_descriptives.csv: unweighted district summaries, not pooled effects.
- outputs/results.json: programmatically generated models, screening counts, reliability, QA tests, runtime versions. outputs/validation_checks.csv: named checks and pass indicators.
- mock_training_packets.csv: fictional abstract/full-text snippets generated from the scripted eligibility key. These prompts illustrate case decisions; they are not realistic complete source documents and are not evidence of a human review.

## Version 2.0 additions
- public_writing_to_learn.csv: 48 historical effect rows from printed package data, selected columns, grade code 1–4 and missing moderators preserved.
- wwc_search_hits.csv: two actual bounded web queries, captured returned ranks/URLs, canonical ID, date, duplicate indicator.
- wwc_screening_log.csv: canonical study-page or guide disposition, access status, source URL, rationale.
- wwc_review_extract.csv: study ID, review-specific ID/context/date, standards/protocol edition, comparator, source-reported rating, outcome headline, analytic N, locator.
- wwc_math_findings_extract.csv: linked review and study ID, period, outcome N, group means where displayed, significance label, WWC improvement index, main/supplemental status, source URL and no-pooling justification.
- outputs/v2/advanced_results.json: nested calendar CR2, jackknife, writing REML, HKSJ, moderators, robust sensitivity, output-derived QA. calendar_cluster_leverage.csv: cluster leverage trace; writing_leave_one_effect.csv: individual-deletion fits.
- outputs/v2/wwc_map_results.json and wwc_validation.csv: captured retrieval reconciliation and extraction linkage. All quantities in WWC map are source-reported extraction, not recomputed meta-analysis inputs.

## Version 3 additions
- wwc_rec6_studies.csv: study_id, abbreviated source citation, printed/PDF page (1-indexed), historical source WWC rating, source design label, maximum participant N (not verified unique N), grade, duration, paraphrased comparison, URL, extraction status.
- wwc_rec6_domain_effects.csv: study and domain keys, effect (guide domain average rounded as reported), source significance marker (literal guide * for p ≤ .05), source rating and page, URL, sampling variance blank (unavailable). Multiple domains per study are dependent.
- wwc_rec6_independent_review_template.csv: 83 pending verification records (27 study and 56 domain rows). No reviews completed.
- outputs/v3/wwc_rec6_domain_reconciliation.csv: source published counts, estimates and intervals, extracted counts and descriptive median/range. Not independently re-estimated pooled results.
- outputs/v3/wwc_rec6_page_audit.csv: printed page and extracted study/domain counts.
- outputs/v3/writing_missing_evidence_grid.csv: number and assumed SMD of hypothetical additions, constant assumed variance .0605, total k, refit mean and tau², modified HKSJ CI and zero-inclusion flag. Three k=0 baseline rows.
- outputs/v3/writing_leave_one_author_year.csv: proxy group omitted, number removed, refit mean, interval, tau².
- outputs/v3/writing_duration_missing_sensitivity.csv: scenario, assigned weeks (blank for complete case), k, slope per week and modified HKSJ interval.

## V4 primary-report track
- v4_primary_screening.csv: every V3 guide ID, explicit eligibility disposition, family, access, retrieval rationale, primary URL and DOI. Pending is not an exclusion for absence of effect.
- v4_retrieval_log.csv: targeted lookup phrases and retrieval outcomes; not complete search exports.
- v4_study_family_register.csv: report-to-family mapping, source evidence about overlap, role. Reanalysis not additional study.
- v4_adjusted_extraction.csv: source adjusted ES, effect type, source F/t or model coefficient and SE, tabulated arm Ns, outcome/contrast/role, source and caution. outputs/v4/adjusted_effects.csv adds J correction, converted test, approximate yi/SE/variance and normal CI.
- v4_raw_extraction.csv: directly extracted arm Ns, means, SDs, outcomes and source. outputs/v4/raw_effects.csv calculates pooled SD, raw d and J-corrected g, approximate variance and CI. Raw and adjusted estimands distinct.
- outputs/v4/meta_sensitivity.csv: one independent-appearing effect per family per fit; variance multiplier, k, REML mean/tau², alternative optimizer tau², normal and modified HKSJ intervals, Q/I² and common-effect results.
- v4_methodological_appraisal.csv: structured source-informed quality/uncertainty notes, no independent official rating.
- v4_independent_checklist.csv: pending human verification; no human signatures or completed second extraction.
