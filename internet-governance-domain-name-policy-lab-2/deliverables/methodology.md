# Methods, assumptions and data dictionary — Version 2.0

## Research question
How could a policy implementation manager translate adopted recommendations into a documented, feasible workplan while preserving policy intent, engaging affected stakeholders, and communicating uncertainty?

## Evidence
36 distinct official sources from ICANN/GNSO support a bounded documentary case. The 16-row recommendation register uses source/locator, paraphrase, formal Board action, and a separate illustrative acceptance criterion. It covers all 14 Phase 2 recommendations from the 7 October 2024 report plus two selected Phase 1 recommendations (7.4, 7.5). Phase 1 itself contains 58 recommendations and 11 guidance items; no exhaustive Phase 1 traceability claim is made. The Phase 2 report contains six nonempty guidance items; the register excludes guidance rather than conflating it with adopted policy recommendations. No policy effective date is inferred. The Board adopted the remaining two Phase 1 recommendations on 30 Oct 2025 and 14 Phase 2 recommendations on 7 Jun 2026. Check the official implementation listing for current status.

## Data construction
Python standard-library generator uses seeded pseudorandom numbers (421). It creates 240 fictional work items (6 groups × 40) and 600 fictional submissions (six groups × 100). Topics, stances and disposition are assigned by a documented generator; no real submissions, people, domain labels, observed registry/registrar results, actual budget, DNS traffic or implementation records are used. Theme text repeats by design. Language tags are synthetic and not actually translated comments. The scenario is instructional, not predictive.

## Measures
- Baseline forward pass: earliest start is one week after the maximum predecessor finish, or week 1 for a source node. Finish is start + duration − 1. DAG constructed in topological order; predecessor links include cross-stream gates.
- Forecast uses same DAG with each task duration increased by seeded local delay. All downstream delays propagate. Backward pass uses project baseline finish; latest finish is minimum successor latest start minus one. Slack = latest finish − earliest finish. Zero slack identifies baseline critical tasks (possibly multiple paths).
- Status at week 18: complete if forecast finish ≤18; in progress/at risk if forecast start ≤18 but unfinished; otherwise not started. At risk requires positive slip >2 weeks. This is an assumed state, not observed project progress.
- Risk score = ordinal probability × impact (both 1–5); active high risk is score ≥15 and unfinished. This is not an estimated probability, financial exposure or severity prediction.
- Planned cost = assumed work hours × assigned stream rate. Fictional spent-to-date is seeded. It is not a cost-to-complete forecast or real expenditure. Scenario cost = baseline × (1 + rate uplift) × (1 + contingency); cap headroom equals cap minus modeled cost. No assumed cost relationship with duration capacity.
- Scenario finish: ceiling(duration / capacity multiplier) + local delay, propagated through DAG. 27 combinations of three capacity values (.8, 1, 1.2), contingency (0, 10, 20%) and rate uplift (0, 10, 20%). This is not staff optimization or resource leveling.
- Consultation shares are descriptive counts with explicit denominators; balanced artificial groups are not representative public opinion. Stance is not policy consensus. Disposition is generated, not a real response.
- Scripted coder B agrees with generated primary theme by a seeded mechanism. Cohen’s κ = (observed agreement − expected chance agreement)/(1 − expected chance agreement), expected chance agreement from paired marginal counts. It demonstrates a formula, not actual human intercoder reliability.
- Weighted options: arithmetic mean of assumed 1–5 ratings normalized by nonnegative weights. Hard technical, policy, and approval constraints override scores.
- Decision exercises: selected preferred choices and feedback reflect scenario reasoning. Scoring is pedagogical, not certification.

## Schema
workstreams.csv: id, stream, fictional owner, task, semicolon-delimited predecessor IDs, phase, duration/local_delay (weeks), planned hours/cost (USD), probability/impact (ordinal), recommendation (traceability ID), start/end/forecast start/finish (weeks), baseline slack, critical flag, status, spent-to-date (USD).
consultation.csv: id, group, primary theme, simulated coder B, stance, templated text, review_required, disposition, language tag, source-linked rec_id.
recommendations.csv: id, phase, number, policy paraphrase, source ID, exact locating section, Board action, illustrative acceptance.
raci.csv: fictional workstream, accountable/responsible/consulted/informed roles.
sources.csv: id, title, URL, scope and review date. 
scenarios.csv: duration capacity multiplier, contingency %, rate uplift %, finish week, modeled USD budget.
computed_summary.json: deterministic metrics. Reproduce in Python; independent base-R replication executed successfully using WebR (R 4.6.0). The R output in r_replication_summary.csv matches all ten corresponding Python summary measures, with Cohen’s κ matching at four decimal places; the script independently reconstructs the DAG, critical slack, 27 scenarios and agreement. No real empirical statistical inference.

## Illustrative consultation codebook and adjudication
Code one primary theme per fictional submission; choose the most specific concern, not the stakeholder's identity. Multiple concerns should be retained in the issue register but are not counted twice in these primary-theme totals. 
- Technical feasibility: system interoperability, IDN table validation, variant matching, or interface constraints.
- Operational burden: registrar or registry workflow, staffing, support, or administrative effort.
- Language access: translation, script accessibility, inclusive outreach, or Universal Acceptance concerns.
- Transparency: documentation, decision rationale, visibility, or clearly published guidance.
- Policy intent: interpretation of adopted recommendation, scope, or perceived policy inconsistency.
- Implementation timing: sequencing, dependencies, transition periods, or scheduling.
For a real study, train independent coders with examples, pilot the codebook, calculate agreement before adjudication, document disagreements and trace any changes to the original excerpts. A disagreement records a review need, not proof that either code or substantive policy view is wrong.
