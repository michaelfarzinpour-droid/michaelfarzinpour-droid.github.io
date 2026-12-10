# Version 4.0 | Implementation and oversight toolkit
Independent AI-assisted fictional case. No agency has approved these measures, costs or recommendations.

## Charter
Decision: whether to validate a checklist and triage pilot using authorized data. Sponsor: fictional agency director; analyst coordinates with finance, operations and quality. Scope: intake through decision, preserve eligibility and assisted/mail channels. Out of scope: statutory eligibility changes, staffing reductions, actual appropriation. Baseline: 12 weeks; compare subsequent 12 weeks. Deliverables: data dictionary, workflow map, control chart, finance reconciliation, brief. Acceptance: ≥97% accuracy, ≥70% timely accurate, ≤20% rework, ≤12 days median; targets fictional. No expansion if accuracy guardrail fails or access barriers are unresolved. Finance validates budget realization separately.

## RACI and Gantt (illustrative 90-day)
| Work | Days | Responsible | Accountable | Consulted | Informed | Dependency / gate |
|---|---|---|---|---|---|---|
| Scope/authority | 1–10 | Analyst | Sponsor | Counsel, data steward | Oversight liaison | Approval of scope |
| Baseline extraction | 8–25 | Data steward | Sponsor | Analyst, QA | Finance | Access and definitions |
| Map and observe process | 15–30 | Operations | Sponsor | Staff, access lead | Analyst | Validated bottleneck |
| Train and test checklist | 26–45 | Training lead | Operations | Quality, access lead | Sponsor | Accessibility and QA signoff |
| Run limited pilot | 46–70 | Operations | Sponsor | Analyst, quality | Finance | Weekly guardrails |
| Verify fiscal mechanism | 55–78 | Finance | Sponsor | HR, budget staff | Analyst | Evidence of spending reduction |
| Review and decision brief | 79–90 | Analyst | Sponsor | All leads | Oversight liaison | Continue/revise/stop |

## Risk and issue register
| ID | Risk | Probability / severity | Trigger | Mitigation | Owner |
|---|---|---|---|---|---|
| R1 | Accuracy deteriorates | M/H | <97% weekly | Pause expansion; independent decision sample | QA |
| R2 | Digital exclusion | M/H | Access complaints or channel delays | Maintain assisted and mail; usability review | Access |
| R3 | Data definitions drift | M/H | Unreconciled counts or schema change | Freeze definitions; log revisions; rerun baseline | Data steward |
| R4 | Cash savings unsupported | H/H | No finance-verified mechanism | Report capacity only; revise fiscal scenario | Finance |
| R5 | Queue displacement | M/M | Tail or downstream delays rise | Map downstream process; monitor P90 | Operations |
| R6 | Staff adoption stalls | M/M | Checklist use <80% | Coaching and feedback; investigate burden | Training |

Issue log example: I01 missing survey feedback; owner analyst; due day 25; status open; compare response rates by channel. I02 delayed checklist translation; owner access lead; due day 45; status open; launch gate blocked until resolved. I03 unsupported staffing reduction assumption; owner finance; due day 78; status open; remove unverified cash from brief. Change request CR01: change checklist wording only after counsel/access review; record requested change, impact, approver, date and revised baseline. Escalate guardrail failures same day to sponsor; weekly issue review; milestone approval recorded in minutes.

## RBA Turn-the-Curve action plan
- How much: weekly received cases, denominator all applications; volume held fixed in generator, not observed demand.
- How well: rework, accuracy, median, P90; balance speed with mission quality.
- Better-off proxy: timely accurate decision; baseline 44.4%, post 71.8%, target 70%. No population outcome is measured.
- Story behind curve: investigate intake completeness, queue capacity, complexity and channel access. Observed synthetic flags suggest hypotheses; staff observation and interviews needed.
- Partners: intake staff, QA, accessibility lead, finance, applicants, oversight liaison.
- What works: test accessible checklist and triage; avoid premature expansion. Planning forecast without change = flat baseline 44.4% (assumption), with action = target 70% by day 90 (goal, not forecast model).
- Actions: intake lead tests checklist day 45; QA samples decisions weekly; analyst publishes balanced measures day 90; finance verifies spending offsets day 78. Revise if rework exceeds 20% or timely accurate falls below 70% for two consecutive weeks; pause for accuracy below 97%.

## Root-cause hypothesis matrix (fishbone)
People: training variation → observe checklist use; methods: unclear submission rules → inspect packet completeness; technology: form validation → test accessible errors; materials: outdated guidance → compare versions; measurement: timestamps inconsistent → audit samples; environment: variable demand and staffing → compare arrival and capacity records. None is an established cause. FMEA in data/fmea.csv uses fictional 1–10 scores (severity, occurrence, detection difficulty); review any severity ≥9 independently of RPN.
