# Illustrative research protocol, proposal and review plan

Prepared as a fictional state education agency work sample; not submitted, preregistered, funded or approved.

## Proposed questions and estimands
1. What is the district rollout effect on first-year college enrollment? Primary: equal-weighted post-treatment group-time ATT, never-treated comparison. Secondary: event-time effects and persistence/credential outcomes, reported separately.
2. What is the local effect of eligibility at a score of 70? Primary: triangular local linear h=10; six sensitivity windows. Avoid global extrapolation.
3. Does a comparative monthly outcome gap change at implementation? Primary HAC lag 3; lags 1,6,12 as sensitivity. Confirm timing and differential shocks.
4. What is the effect of a randomized offer of advising? Primary school-clustered ITT; report take-up, attrition, bounds, and baseline balance.
5. How sensitive is observational CTE comparison to measured selection? Five-fold AIPW, report overlap and naive contrast. Do not assume unmeasured confounding absent.

These are illustrative analysis-plan specifications written after the simulation, not a prospective preregistration. For real research, timestamp protocol before access to outcomes; specify eligibility, exclusions, primary outcome definitions, missingness handling, multiplicity (Holm adjustment within secondary outcome families), subgroup interactions, power, and amendment log. Preserve a negative or imprecise result.

## Data management and operational plan
Proposed identifiers: salted student pseudonym, school/district IDs, cohort, follow-up wave; distinguish non-enrollment from no observed record. Confirm unique keys, school-district crosswalk dates, enrollment file coverage and transfer linkage. Use encrypted storage, role-based access, restricted linkage key, audit logs, data retention and destruction schedule, and minimum-necessary access under signed agreements. Do not publish actual student records. Illustrative public output rule suppress cells n<10 and complementary cells where subtraction could recover them; actual thresholds depend on agency rules. No confidential data used here.

## WWC-informed internal review (not official standards determination)
- Randomization: confirm assignment logs and recruitment timing; cluster-level assignment and uncertainty at school level; review joiners/leavers and differential attrition. Do not infer equivalence from nonsignificance.
- RD: confirm cutoff and forcing variable integrity, no manipulation, baseline continuity, appropriate local models and uncertainty; robust bias correction remains outstanding.
- DiD/CITS: document treatment timing, comparison selection, counterfactual trend assumptions, potential confounds and contemporaneous shocks. Pretrend tests cannot establish identification.
- Outcomes: validate independent, reliable measures, harmonized time windows and analytic denominators. Report exclusions and deviations. An internal checklist cannot award a WWC rating. Reference: https://ies.ed.gov/ncee/wwc/Handbooks (Version 5.0).

## Mixed methods implementation plan
Recruit purposive sample of students, counselors, faculty and employers across high/low uptake sites; obtain required consent/assent and IRB/agency approval. Ask about eligibility communication, scheduling, transport, fees, course capacity, credit transfer, advising, and work-based learning coordination. Use neutral prompts and document nonresponse. Train two coders with a shared codebook, independently code pilot excerpts, reconcile discrepancies, version the codebook and double-code a prespecified subset. Compare themes with site implementation and outcome metrics in a joint display, including discordant cases. No interviews have occurred.

## Fictional 12-month proposal and deliverables
Budget retained from V5: $420,000 total ($220k personnel, $66k fringe, $24k security/data, $20k interview/accessibility, $10k travel, $10k dissemination, $70k indirect). Confirm negotiated indirect cost base in a real bid. Months 1–2 scoping and protocol; 3–4 data agreements and quality review; 5–7 quantitative work; 8–9 qualitative collection and joint displays; 10–11 independent reproducibility review and manuscript; 12 dissemination. Quantitative lead approves specifications, analyst prepares code and logs, independent reviewer reruns analyses, project director manages scope and client approvals. Weekly issue log, monthly partner reports, escalation for missing data or delayed approvals. Deliver analysis plan, source register, data dictionary, scripts, tables, policy brief, technical report and accessibility-reviewed briefing. No awarded funding or actual client relationship.
