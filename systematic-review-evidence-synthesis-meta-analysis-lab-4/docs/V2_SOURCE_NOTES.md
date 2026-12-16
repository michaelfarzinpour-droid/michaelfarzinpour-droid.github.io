# Version 2.0 source notes and evidence-map protocol
## Public writing-to-learn dataset
Bangert-Drowns, R. L., Hurley, M. M., & Wilkinson, B. (2004). The effects of school-based writing-to-learn interventions on academic achievement: A meta-analysis. *Review of Educational Research, 74*(1), 29–58. https://doi.org/10.3102/00346543074001029

Numeric rows (selected fields): https://rdrr.io/cran/weightr/man/dat.bangertdrowns2004.html (printed full 48-row dataset in example output). Reprint credited to Wolfgang Viechtbauer and metafor. Author strings normalized for proxy grouping. Data definitions and reproduced REML/mixed-effects reference estimates: https://wviechtb.github.io/metadat/reference/dat.bangertdrowns2004.html . Study effects are bias-corrected; variances assumed equally sized arms from total N by dataset authors. No articles were newly searched, extracted or rated in the writing-to-learn track; overlap is unverified.
- id unique row ID, author_group normalized label, year publication year; grade 1 elementary / 2 middle / 3 high school / 4 college; length_weeks duration, meta_prompt binary metacognitive-prompt indicator; ni total sample, yi bias-corrected standardized difference, vi sampling variance.
- Missing lengths: IDs 34–35. Missing prompts: IDs 18–19. No imputation.

## CR2 and small-sample methods
- Viechtbauer, metafor robust reference: https://wviechtb.github.io/metafor/reference/robust.html (calendar and writing-to-learn reference CR2, df and meta-regression).
- Pustejovsky & Tipton (2018), *Small-Sample Methods for Cluster-Robust Variance Estimation and Hypothesis Testing in Fixed Effects Models*. DOI: https://doi.org/10.1080/07350015.2016.1247004.
- estimatr mathematical notes: https://cran.stat.auckland.ac.nz/web/packages/estimatr/vignettes/mathematical-notes.html (CR2 adjustment, Satterthwaite).
- Cochrane Handbook Chapter 10: https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10.
- Python implements block covariance whitening and variance adjustment, comparing values with worked examples. Working parameters estimated via REML treated as plug-ins. R companion unexecuted.

## Bounded actual WWC evidence map
Scope: web retrieval demonstration, not structured database-wide review. Inclusion for mapping: public WWC study-summary page with K–12 supplemental math tutoring intervention against usual practice or eligible active comparator, math outcomes, experimental/quasi-experimental design, report from 2008–2025, and source page accessible. No primary study extraction or dual independent review; open failures retained as unresolved.
Executed search: date and exact query text, rank, URL and canonical ID for 25 hits in data/wwc_search_hits.csv. One contextual practice guide appears in several fragments and is deduped; studies identified by stable WWC IDs. Search not exhaustive; rank and count may change. Additional searches for methods and locating sources occurred but are not counted in the two mapped runs. Queries selected for demonstration, not prescribed for a registered review. No PRISMA compliance claim.
Source-opened official pages (accessed December 15, 2026):
- https://ies.ed.gov/ncee/WWC/Study/94412 — Codding et al. (2022), Math Corps. Grant Competition review Dec 2024; Department-funded evaluation Nov 2024. See Review Details, Findings, Study Details.
- https://ies.ed.gov/ncee/WWC/Study/91083 — Guryan et al. (2023), Saga. Single Study Review Oct 2026, math achievement outcome table, Study Details. Sample of boys, urban Chicago, outcome-specific N.
- https://ies.ed.gov/ncee/WWC/Study/90512 — Powell et al. (2021), Pirate Math. Department-funded reviews June 2026; combined-vs-usual and Equation Quest-vs-Pirate Math comparisons. Heading/individual findings require reconciliation with underlying report.
- Context source: https://ies.ed.gov/ncee/wwc/Docs/PracticeGuide/WWC2021006-Math-PG.pdf (excluded from individual study-page map).
Six additional WWC pages are pending because direct source open was unavailable. No populated ratings/outcomes derive from them. Do not infer missing means absent.

Files: search hits (all captured returns), screening log (10 canonical dispositions), review extract (5 contrast/review entries), math findings (10 outcome-level entries, including supplemental and overlapping). Study-level header N not substituted for outcome N. No pooling: improvement index is not SMD, selected extraction lacks suitable variances and comparisons are dependent. Status and quality judgments are source-reported or pending, never generated official WWC ratings. For formal synthesis, capture full reports, comprehensive search, design features, comparison-level adjusted effect/variance, covariance and independent reviewer resolution.

## Evaluation status
outputs/v2/advanced_results.json, advanced_validation.csv, wwc_map_results.json, wwc_validation.csv, charts are executed outputs. Prior outputs/results.json and baseline QA document Version 1.0. Combined QA aggregates distinct checks; not certification of review quality or human verification.
