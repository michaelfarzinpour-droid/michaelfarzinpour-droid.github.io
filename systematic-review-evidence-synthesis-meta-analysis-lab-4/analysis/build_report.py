from pathlib import Path
import json
R=Path(__file__).resolve().parents[1];r=json.loads((R/'outputs/results.json').read_text());p=r['public'];m=p['nested'];a=p['two_level'];f=p['fixed'];s=r['mock'];k=s['flow'];a1=s['title_agreement'];a2=s['fulltext_agreement'];qa=len(r['qa'])
def fmt(x):return f'{x:.3f}'
def interval(x):return f"{fmt(x['lo'])} to {fmt(x['hi'])}"
models='\n'.join(f"| {n} | {v['n']} | {fmt(v['estimate'])} | {interval(v)} | {v['I2_REML']:.1f}% |" for n,v in s['models'].items())
report=f"""# Systematic Review, Evidence Synthesis & Meta-Analysis Lab 1.0
## Technical research report | December 15, 2026

**Independent AI-assisted portfolio project.** Two separate components: (1) executed secondary analysis of 56 published historical education effect estimates; (2) simulated review operations and tutoring synthesis using fictional records. This is neither a completed systematic review nor an official AIR/WWC evaluation. The R companion is provided for user execution; the verified runs used Python.

## Executive summary

The central question in this laboratory is not simply whether pooled effects differ from zero, but whether an estimate remains interpretable once methodological dependence, missing information and research context are considered. The public benchmark examines standardized achievement differences associated with modified versus traditional school calendars. A two-level random-effects model treating estimates as independent returned {fmt(a['estimate'])} (95% normal CI {interval(a)}). Accounting for school estimates nested within districts yielded {fmt(m['estimate'])} ({interval(m)}). The interval widened materially, and a simple district-count t sensitivity crossed zero. The normal plug-in prediction interval also spans negative and positive effects. Historical estimates are heterogeneous; neither a positive average nor a nominally significant model justifies a universal calendar policy.

The separate operations exercise tracks 300 fictional search records, 260 unique records, 60 mock full-text decisions, 36 eligible mock studies and 32 calculable effects. It illustrates explicit eligibility, reconciliation, missing-data exclusion, quality screening, reproducible effect calculations and sensitivity analysis. All of these counts are generated training data and must not be confused with the published benchmark.

## Research questions and design

1. How does accounting for district-level dependence alter the magnitude and uncertainty of historical school-calendar achievement estimates?
2. How stable is the estimate across district exclusions, variance assumptions and an exploratory study-year moderator?
3. How would a review team operationalize a transparent search, screening, data extraction, quality appraisal and synthesis workflow for a separate tutoring evidence question?

The real-data track is a reproduction and extension of the worked example of Konstantopoulos (2011) as documented in the metadat/metafor project. The observations span 1976–2000 and include 56 school-level estimates nested in 11 districts. The data represent a subset of studies related to Cooper et al. (2003), not an independently found or comprehensive study corpus. Original designs, attrition, baseline measures, sample overlap and study-level bias judgments are absent. The mock track is a prospective workflow design illustrated by deterministic synthetic data; there were no actual searches, PDF retrieval or independent reviewer actions.

## Public data: methods

Let y_i denote the published standardized mean difference and v_i its sampling variance. The primary model is y_ij = μ + u_j + w_ij + e_ij, with district random effect variance σ²_d, within-district school random effect variance σ²_s, and sampling variance v_ij. The marginal covariance matrix is diag(v + σ²_s) + σ²_d ZZ′, where entries of ZZ′ identify shared districts. Sampling errors are assumed independent conditional on these random effects; this is not verifiable from the aggregate data.

Python implements profiled REML with generalized least squares: β̂ = (X′V⁻¹X)⁻¹X′V⁻¹y. It minimizes one-half of log|V| + log|X′V⁻¹X| + residual′V⁻¹residual over nonnegative variance components. The numerical solver uses multiple starting points for the nested specification. Findings were compared with the numeric reference from the published package documentation (not a separate locally executed R fit).

Primary normal intervals use estimate ± 1.96 SE. A simple sensitivity substitutes t(10) for 1.96, preserving the model-based SE: it illustrates fragility to the limited number of clusters and is not a CR2 robust estimator. The approximate normal plug-in prediction interval for a new school's underlying effect in a new district uses sqrt(σ²_d + σ²_s + SE²), assumes normal random effects and ignores variance component estimation uncertainty. The designated formula and interpretation are distinct from within-district predictions.

## Results: public benchmark

| Model | Standardized mean difference | 95% CI |
|---|---:|---:|
| Fixed-effect diagnostic | {fmt(f['estimate'])} | {interval(f)} |
| Two-level REML; independence assumption | {fmt(a['estimate'])} | {interval(a)} |
| Three-level REML; districts and schools | {fmt(m['estimate'])} | {interval(m)} |
| Three-level t(10) critical-value sensitivity | {fmt(m['estimate'])} | {fmt(m['t_lo'])} to {fmt(m['t_hi'])} |

The fixed-effect result is not the preferred substantive model. The conventional two-level heterogeneity diagnostic was Q({f['df']}) = {f['Q']:.2f}, I² (REML formulation) = {a['I2_REML']:.1f}%, τ² = {fmt(a['variances'][0])}; these diagnostics assume independent estimates and should not be treated as valid cluster-adjusted tests.

The nested model partitions estimated heterogeneity into district variance {fmt(m['variances'][0])} and school-within-district variance {fmt(m['variances'][1])}. Approximately {100*m['icc']:.1f}% of estimated true-effect variance is at the district level under the model. The approximate prediction interval is {fmt(m['prediction_lo'])} to {fmt(m['prediction_hi'])}, indicating that the spread of potential effects is substantially wider than uncertainty about the average. A lower prediction bound below zero does not demonstrate that a specific district will be harmed.

Leave-one-district-out refits yielded point estimates from {fmt(p['loo_min'])} to {fmt(p['loo_max'])}; omission changes magnitude without reversing the point estimate. This does not establish robustness of statistical significance. The exploratory year coefficient was {fmt(p['year_slope_per_decade'])} standardized units per decade (model SE {fmt(p['year_slope_se'])}); an observational study-year term cannot isolate a temporal effect. Study year varies inside one district, so it is entered at the recorded observation level. The descriptive funnel plot is not a conclusive publication-bias test; both district dependence and heterogeneous settings are material complications.

Figures: [model comparison](../outputs/public_model_comparison.png), [full forest](../outputs/public_forest.png), [district exclusion](../outputs/public_sensitivity.png), [funnel plot](../outputs/public_funnel.png).

## Simulated systematic review operations

The training question concerns supplemental tutoring and mathematics achievement, not calendar modification. See [protocol](REVIEW_PROTOCOL.md) for proposed eligibility/search strings, data extraction and analysis plan. The scripted flow reconciles:
- {k['identified']} records − {k['duplicates']} duplicate imports = {k['screened']} screened.
- {k['screened']} − {k['title_excluded']} excluded = {k['full_text']} mock full-text decisions (all assumed available within the exercise).
- {k['full_text']} − {k['full_text_excluded']} excluded = {k['included_qualitative']} eligible mock studies.
- {k['included_qualitative']} − {k['missing_effect']} incomplete effects = {k['quantitative']} quantitative estimates.

Fictional title/abstract labels agreed on {100*a1['agreement']:.1f}% (Cohen κ = {a1['kappa']:.3f}, {a1['disagreements']} disagreements). Full-text labels agreed on {100*a2['agreement']:.1f}% (κ = {a2['kappa']:.3f}, {a2['disagreements']} disagreements). Because these are generated labels, the statistics demonstrate calculation and workflow mechanics only. If encountered in actual screening, the lower full-text agreement would warrant clarification of exclusion criteria and additional calibration before continuing. The 216 mock dual-extracted fields include {s['extraction_discrepancies']} introduced discrepancies; adjudication uses the scripted canonical value, not source review by humans.

The simulated quality file flags {s['quality_counts']['Higher concern']} of 36 studies as higher concern; the flags are not validated risk-of-bias ratings or WWC judgments. The [WWC crosswalk](WWC_CROSSWALK.md) identifies required study documentation and distinguishes exercise fields from official design-specific appraisal.

The mock estimates are approximate Hedges g, computed from independent-group summary inputs: pooled SD s_p, degrees of freedom df=n_t+n_c−2, J≈1−3/(4df−1), g=J(Mean_t−Mean_c)/s_p, approximate v=J²(1/n_t+1/n_c)+g²/(2df). This illustrative estimator does not incorporate clustering or adjusted QED estimands. In an actual review, extract design-consistent estimates and standard errors, model sample overlap, and audit effects against reports before pooling.

| Simulated set | k | Mean g | 95% normal CI | I² (REML) |
|---|---:|---:|---:|---:|
{models}

The mock lower-concern subset has a smaller point estimate and wider interval. Because the records were generated, this is an illustration of sensitivity, not evidence that tutoring is effective or that methodological quality causes smaller effects. The all-study and subset results must not be compared as independent contrasts.

## Limitations and recommendations

The public analysis supports the methodological recommendation to account for dependence in hierarchical education evidence. It does **not** support a contemporary district calendar decision on its own. Study designs and methods are not available in this aggregate sample; current policy context, effects by population, equity, implementation and other outcomes remain unknown. The fitting procedure assumes independent sampling error and normally distributed random effects. Only 11 clusters provide limited information for inference; variance component estimates and the prediction interval are uncertain. No formal certainty-of-evidence rating, design-specific WWC review or publication-bias correction was made.

For decision-support, commission a current, protocol-guided search, dual screen and extract original studies, assess design-specific quality and applicability, predefine primary outcomes, and account for correlated estimates before synthesis. Pilot a proposed intervention only with clear implementation and outcome measures, an appropriate comparator and agreed decision criteria. Present average effects with uncertainty and contextual variability; avoid a binary “works/does not work” statement.

## Reproducibility and quality assurance

All {qa} scripted validation checks passed, including public benchmark estimates and variance components, unique IDs, record reconciliation, reviewer/extraction linkage, positive sampling variance and model convergence. The data, exact code, CSV and JSON outputs, diagnostic figures and limitations are included. Python was executed locally in the development environment; R is provided as a companion implementation and is not tested here. User execution, inspection and independent replication remain recommended before representing this as personal technical work.

## References and disclosure

See [sources](SOURCES.md) for the published dataset, reference model, PRISMA 2020, WWC handbook and meta-analysis guidance. The lab, data generation, research interpretation and code were created with AI assistance. No primary human review, AIR commission, WWC certification, registration, grant award or completed primary evaluation is claimed.
"""
(R/'docs/RESEARCH_REPORT.md').write_text(report)
brief=f"""# Decision briefing | Evidence synthesis and educational research
**Independent AI-assisted work sample | December 15, 2026**

## The finding
The historical school-calendar benchmark includes **56 effect estimates in 11 districts**. The conventional independence model yields **{fmt(a['estimate'])}** (95% CI {interval(a)}); a nested REML model yields **{fmt(m['estimate'])}** ({interval(m)}). A district-count t sensitivity yields {fmt(m['t_lo'])} to {fmt(m['t_hi'])}; the approximate new-district/new-school prediction interval is {fmt(m['prediction_lo'])} to {fmt(m['prediction_hi'])}.

## What this means
Accounting for clustering materially widens uncertainty. Variability across educational settings is not captured by a pooled mean alone. The historical subset does not provide underlying study-design evidence or current applicability, and the sensitivity interval includes zero.

## Decision recommendation
Do not use this benchmark alone to recommend calendar changes. Advance a current protocol-driven review and use its design-specific quality, population and implementation evidence to determine whether any pilot is warranted.

## Operations demonstration
A separate fictional tutoring workflow reconciles 300 records to 36 eligible mock studies and 32 complete effect inputs. The fictional full-text agreement of {100*a2['agreement']:.1f}% illustrates why reviewer calibration and documented adjudication matter. All {qa} coded checks passed. Neither simulated estimates nor labels are substantive evidence about tutoring.

## Delivery and next steps
1. Confirm decision question, evidence standards and eligibility with client and methodologist.
2. Register protocol, execute reproducible searches, dual-review reports, extract adjusted effects and appropriate sampling variances.
3. Apply design-specific study appraisal; synthesize with dependence and sensitivity checks.
4. Deliver accessible evidence tables, summary and implementation decision criteria, independently verified.

**Not claimed:** a completed systematic review, official WWC ratings, R execution, actual stakeholder engagement, or professional review leadership.
"""
(R/'docs/DECISION_BRIEF.md').write_text(brief)
