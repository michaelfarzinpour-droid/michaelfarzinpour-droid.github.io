# Systematic Review, Evidence Synthesis & Meta-Analysis Lab | Version 2.0
## Advanced methods, bounded evidence map and technical report
Prepared for Michael Farzinpour | December 15, 2026 | Independent AI-assisted work sample.

### Executive summary

This version extends the original laboratory in two directions: more defensible inference from hierarchically structured quantitative evidence, and a real-source evidence map that explicitly documents the limits of an incomplete search. The lab contains **104 published effect estimates across two separately modeled historical education datasets** (56 calendar effects, 48 writing-to-learn effects); a bounded WWC evidence map with 25 returned web-search hits; and the distinct Version 1.0 simulation of 300 fictional tutoring records. These tracks answer different questions and are never combined into one meta-analysis.

A standard multilevel analysis of the calendar dataset returned a mean standardized difference of 0.185 (95% normal CI 0.019 to 0.350). Applying CR2 bias-reduced cluster-robust inference with Satterthwaite degrees of freedom yielded the same point estimate but a confidence interval of -0.004 to 0.373 (df 9.86, p=0.0541). The model-based and cluster-sensitive results therefore differ at a conventional nominal 0.05 threshold. The estimate does not cease to exist when its confidence interval crosses zero; the distinction concerns uncertainty and the amount of evidence supporting a directional inference.

For the independent writing-to-learn benchmark, a REML model yielded 0.222 (95% normal CI 0.132 to 0.312) with I²=58.4%. The approximate t plug-in prediction interval (-0.237 to 0.681) spans negative and positive effects. A duration coefficient suggests a positive cross-study association, but grade differences collectively were not supported at a nominal 0.05 level, and unmeasured implementation and context can confound moderator associations.

The real-source WWC component demonstrates how study identification, review-specific judgments, and outcome-specific findings are distinct units of evidence. It is a **bounded search demonstration, not a comprehensive systematic review**, and no original WWC rating was made. Of nine candidate study pages, three were opened successfully. Six were retained as unresolved rather than excluded or treated as verified. Five specific WWC reviews and ten math outcome entries are linked to three source pages; they were intentionally not pooled.

## 1. Design and data provenance

The calendar dataset is derived from published dat.konstantopoulos2011 numeric observations (1976–2000, 11 districts). The writing-to-learn data comprise selected columns (identifier, author group, year, grade, duration, metacognitive prompt indicator, total sample size, corrected SMD and sampling variance) transcribed from the printed dat.bangertdrowns2004 data in the weightr documentation, originally credited to metafor and documented in metadat. The latter includes 48 writing-to-learn estimates, including 21 college-level entries; the K–12 subgroup uses 27. Sampling variances were estimated by the source dataset authors assuming equally sized treatment/comparison groups when only total N was available. Across both datasets, study designs, overlap, study-specific certainty and contemporary applicability cannot be verified from the aggregate data alone. Writing author-year groups are reporting proxies (45 distinct labels), not verified shared samples.

The WWC map and synthetic workflow do not supply effects for the two public meta-analyses. The new map records real review summaries, not newly extracted primary-study effect sizes. The mock tutoring data remain explicitly fictional. The [baseline technical report](RESEARCH_REPORT.md) documents the original models and simulated workflow.

## 2. Cluster-robust inference: calendar benchmark

The marginal covariance of the hierarchical model is V=diag(v+σ²_school)+σ²_district ZZ′. With Cholesky factor L, whiten y and X as y*=L⁻¹y and X*=L⁻¹X; GLS becomes OLS in the transformed space. For cluster j, define H=X*(X*′X*)⁻¹X*′, residual-maker R=I−H, e=Ry*, and A_j=(R_jj)⁻¹/². With B=(X*′X*)⁻¹, the adjusted score for a district is B X*_j′A_j e_j. The CR2 coefficient variance is the sum of adjusted score outer products. For contrast c, give p_j=R[:,j] A_j X*_j B c; the Satterthwaite df is (tr G)²/tr(G²), where G_jk=p_j′p_k. This working-covariance calculation treats fitted variance components as plug-in quantities, relies on independence between clusters, and does not resolve unidentified primary sampling dependence.

| Inferential method | Estimate | SE | 95% CI |
|---|---:|---:|---:|
| Three-level REML, normal | 0.185 | 0.085 | 0.019 to 0.350 |
| CR2, Satterthwaite | 0.185 | 0.085 | -0.0040 to 0.3734 |
| Delete-one-district refit jackknife | 0.185 | 0.083 | 0.0004 to 0.3690 |

The jackknife re-estimates both variance components after removing each district and applies (G−1)/G variance scaling around the mean deletion estimate, with a t(10) interval centered at the full-data coefficient. This interval narrowly excludes zero, while CR2 narrowly includes it. Such sensitivity is a reason for caution, not to select whichever test best supports a preferred result. The result was checked against documented metafor/clubSandwich output (estimate 0.1847, SE 0.0845, df 9.86, p 0.0540, CI −0.0038 to 0.3733). Python reproduces it closely, not bit-identically; local R execution has not occurred.

[Cluster inference plot](../outputs/v2/calendar_cr2.png)

## 3. Writing-to-learn: replication and exploratory moderators

Apply REML through a profiled inverse-variance model allowing between-study heterogeneity. Published reference mean 0.2219, τ² 0.0499 and Q=107.1061 all reproduced to rounding. HKSJ intervals use the residual weighted-mean-square scale and a t(k−p) critical value; the modified HKSJ option prevents the residual scale falling below one. CR2 uses effect IDs as clusters to replicate the documented example; the repeated-author-year proxy uses 45 label groups and the same diagonal working covariance. Both are sensitivity specifications, not confirmation of sample independence.

| Model | k | Mean SMD | 95% CI |
|---|---:|---:|---:|
| REML normal | 48 | 0.222 | 0.132 to 0.312 |
| HKSJ | 48 | 0.222 | 0.122 to 0.322 |
| CR2 (effect IDs) | 48 | 0.222 | 0.129 to 0.315 |
| CR2 (author-year proxy) | 48 | 0.222 | 0.130 to 0.314 |
| K–12 only, REML normal | 27 | 0.207 | 0.083 to 0.332 |

Leave-one-effect-out point estimates range 0.197 to 0.232; the approximate prediction interval remains wider than the pooled-estimate CI.

Grade moderator: elementary 11, middle 6, high school 10 and college 21. The three-df omnibus Wald statistic is 5.975, p=0.1128. One coefficient may differ from the elementary reference, but the omnibus result does not establish differences among grade levels; multiple comparisons are exploratory.

Duration analysis omits two missing duration values (n=46). Model slope 0.0149 SMD/week; CR2 interval 0.0026 to 0.0273 (df 19.16). A positive slope does not establish that increasing duration causally improves outcomes. Missing duration and metacognitive prompts are handled by complete cases for corresponding models only. Metacognitive-prompt coefficient (univariate) is 0.231; the joint complete-case model (n=44) yields duration 0.0112, prompt 0.168. These illustrate sensitivity to specification, not causal mediation.

[Writing sensitivity](../outputs/v2/writing_models.png) | [Duration meta-regression](../outputs/v2/writing_duration.png)

## 4. Bounded real-source review exercise

Search date: December 15, 2026. The exact two web queries, returned ranks and links are in data/wwc_search_hits.csv. No ERIC, PsycINFO or comprehensive platform export occurred. Queries target public WWC study pages concerning K–12 math tutoring with comparison groups; proposed date window 2008–2025 (publication year, not WWC review year). Canonicalize IDs and consolidate fragments of the same practice guide. This purposive, relevance-ranked web sample cannot estimate completeness, prevalence, study distributions, publication bias or intervention effectiveness. AI-assisted extraction was checked to accessible summaries; no independent human reviewer performed a second adjudication.

| Search stage | Count |
|---|---:|
| Captured web hits | 25 |
| Duplicate/fragment hits removed | 15 |
| Canonical results | 10 |
| Practice guide excluded from study-page mapping (context only) | 1 |
| Individual study-page candidates | 9 |
| Opened source pages included for mapping | 3 |
| Unresolved candidates | 6 |
| Review-specific rows / math outcome entries | 5 / 10 |

Distinguish **review-level** ratings from **study-level** identity. Codding et al. (2022), WWC 94412, includes a grant-competition review under Standards 4.1 judged to meet without reservations, and a department-funded review under Standards 4.1 judged not to meet because of a missing-data procedure. Neither should overwrite the other. The precise difference in contrasts/analyses needs underlying review verification. Guryan et al. (2023), WWC 91083, provides a published Standards 5.0 / Protocol 5.1 judgment, with a mathematics test outcome-specific analytic sample of 1,852 (page header 2,633; sample male). Powell et al. (2021), WWC 90512, includes one combined tutoring-vs-usual-practice contrast and one active-comparator contrast; those share a trial. An accessible computation-domain heading for the latter suggests a positive domain effect but its listed outcomes and review headline do not show statistically significant positive findings. This inconsistency is logged rather than harmonized without support.

Ten outcome rows record source location, comparison and outcome-specific N, significance flags and WWC improvement indices where displayed; improvement indices are not SMDs, and no suitable sampling variance was extracted. No pooling, vote count of effectiveness or official rating assignment. For technical assistance: confirm applicable protocol, design, estimand, domain, contrast, reporting timepoint and source before incorporating any entry.

## 5. Interpretation for a research client

The public historical examples support methodological recommendations about modeling dependence, reporting uncertainty, handling missing moderators and scrutinizing cross-study associations. They do not determine whether a district should implement a tutoring, calendar or writing intervention today. Real WWC reviews illustrate design-specific judgments and contexts but the bounded map is incomplete. A decision-quality review requires a comprehensive preregistered search, original study retrieval, independent dual screening and extraction, multiple-report linkage, design-specific risk-of-bias assessment, correct variances/covariances and vetted synthesis. Consult current WWC reviewer protocols and appropriately trained reviewers before rating studies.

## 6. QA, reproducibility and disclosure

All **61 scripted checks passed** (28 baseline, 21 advanced, 12 map reconciliation). They cover reference estimate, variance, slope, CR2 df/p benchmarks, duplicate hits, review identity, missing values and linkages; they do not certify primary evidence or search completeness. Python ran in the development environment. R/metafor/clubSandwich scripts are written for independent replication, not executed here. The HTML interface has Node logic tests; full browser rendering and actual downloads remain unverified. This AI-assisted project is not AIR commissioned, registered or certified. Before professional use, rerun, inspect sources, record specific personal contributions and resolve the six pending study pages. The original Version 1.0 materials remain in the package for provenance.

See [sources](SOURCES.md) and [Version 2.0 source notes](V2_SOURCE_NOTES.md).
