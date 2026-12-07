from pathlib import Path
import csv
p=Path(__file__).parent/'deliverables'
docs={
'executive_memo.md':'''# Executive decision memorandum
**To:** Fictional California Resilience Partnership Steering Committee  
**From:** Independent consulting simulation team  
**Date:** December 2026  
**Decision requested:** Approve a 90-day planning phase, not unconditional pilot implementation.

## Recommendation
Launch a staged readiness process in two to three locally selected pilot areas, conditioned on verified financing, governance agreements, participatory needs validation, privacy controls, and an equitable capacity-building pathway. The fictional total $2.4 million envelope is an assumption, not a confirmed grant.

## Options
1. **Immediate six-region rollout:** fast but exposes partners to unfunded obligations and weak readiness.
2. **Gated regional pilots (recommended):** 90-day readiness review followed by conditional implementation, with local governance and explicit data-sharing safeguards.
3. **Planning only:** lowest near-term delivery exposure but postpones learning.

## Decision gates
- Signed funding and matching rules; no double counting
- Community priorities validated through compensated engagement
- Tribal sovereignty and participation protocols respected
- Written charter with voting, conflict and escalation provisions
- Workforce job-quality criteria, referral safeguards, measurement baseline
- Project-level risk review and monthly dashboard

## First 30/60/90 days
**30:** commission landscape, confirm client decision criteria, draft charter and engagement protocol.  
**60:** convene working group, test partner eligibility, develop candidate pipeline and costing.  
**90:** select conditional pilots, approve measurement plan, publish decision log and unresolved assumptions.

## Limitations
No observed implementation, real funding commitment, real partner endorsement or causal estimate. Numbers throughout are synthetic or scenario assumptions. See methodology.md.
''',
'landscape.md':'''# California issue landscaping and evidence register
## Decision question
Which climate and economic resilience partnership opportunities justify deeper diligence without conflating community burden, partner readiness, and funder preference?

## Issue intersections
- Extreme heat and energy costs affect housing stability, worker safety and access to services.
- Workforce pathways must address job quality, access barriers and worker voice.
- Public resources, philanthropy and employer contributions have different eligibility, reporting and governance constraints.
- Community members and sovereign tribal governments must not be reduced to one score or generic consultation.

## Public-source starting points (not live-data imports)
1. California Climate Adaptation Strategy, https://www.climateresilience.ca.gov/ — statewide adaptation priorities, including collaboration and tribal knowledge.
2. California Jobs First Regional Investment Initiative, https://www.labor.ca.gov/regional-investment-initiative/ — regional economic planning and community-centered transition.
3. OEHHA CalEnviroScreen, https://oehha.ca.gov/calenviroscreen/maps-data — screening indicators and methodological limitations; current version and dates should be verified before use.
4. Cal OES Adaptation Planning Guide, https://www.caloes.ca.gov/office-of-the-director/operations/recovery-directorate/hazard-mitigation/state-mitigation-planning/ca-adaptation-planning-guide/ — local adaptation planning guidance.
5. California EDD labor market information, https://labormarketinfo.edd.ca.gov/ — regional workforce context.

## Research protocol
Record document title, issuing agency, publication and access dates, geographic unit, measure definition, missingness, intended use, limitations and verification owner. Compare source versions and distinguish policy aspirations from funded opportunities. Conduct interviews only with consent and disclose recruitment and interpretation limits.

## Synthetic scoring
240 generated fictional records, 40 per named region. Burden, access gap and readiness are random numbers on 0–100 scales. Default index = .45 burden + .35 access gap + .20 readiness. The index demonstrates sensitivity, not actual regional need, eligibility or funding suitability. Readiness should inform capacity support rather than automatically exclude high-need communities.
''',
'funding_strategy.md':'''# Funder landscape and financing strategy — fictional exercise
**Scenario envelope:** $2,400,000, entirely uncommitted. Illustrative funding mix: 50% philanthropic, 35% public, 15% employer/private.

| Use | Percentage | Amount |
|---|---:|---:|
| Community grants | 35% | $840,000 |
| Workforce pathways | 25% | $600,000 |
| Heat resilience access | 20% | $480,000 |
| Partnership coordination | 10% | $240,000 |
| Evaluation | 7% | $168,000 |
| Contingency | 3% | $72,000 |

## Financing due diligence
- Funders: philanthropic interests, geography, award restrictions, decision calendar, reporting, recoverability.
- Public programs: program authority, eligibility, procurement, environmental review, duplication, match, allowable costs.
- Private support: conflict of interest, vendor preference, labor standards, data access, reputational risk.
- Pipeline statuses: prospective → screened → invited → submitted → conditional → executed → disbursed.
- Never report prospective or conditional dollars as secured.
- Request written approvals and grant agreements before mobilization.

## Governance safeguards
No funder dictates community representation. Disclose restrictions and private benefits. Fiscal sponsor, indemnification and grant compliance require legal and financial review.
''',
'partnership_charter.md':'''# Cross-sector resilience working group — draft charter
**Status:** Fictional template, not an executed agreement.

## Purpose
Advise on and, within approved delegated authority, coordinate locally grounded climate and economic resilience pilots.

## Membership
Community organization co-chair; agency co-chair; workforce partner; housing/service providers; philanthropic liaison; employers; evaluator. Tribal governments may choose whether and how to engage; participation is never presumed and does not substitute for government-to-government processes.

## Authority and decision rights
Funder retains grant approvals. Implementing entities own operations. Community co-chair and public co-chair set agendas. The working group recommends project choices; it does not obligate funds. Decisions require quorum of 60% of appointed members including one community representative. Strive for consensus; if unavailable, record dissent and escalate to steering committee. Conflict declarations precede funding discussions.

## Operating cadence
Monthly 90-minute convenings; biweekly workstream checks; agendas 7 days ahead; accessible notes in 5 business days; action log with owner and date; quarterly written report.

## Ethics
Accessibility, translated materials as needed, compensated community participation, informed consent, tribal sovereignty, nonretaliation, privacy/data minimization, and recusal for financial conflicts.

## Escalations
Safety/privacy immediately to designated officers; funding or scope issues within 5 business days; unresolved decisions escalated with alternatives and dissent recorded.
''',
'convening_guide.md':'''# Hybrid working group convening guide
## Prework
Share plain-language agenda one week before. Confirm accessible venue, captions, interpretation, transit/childcare and honoraria when appropriate. Invite community input through multiple channels, including asynchronous submissions. Do not treat nonattendance as consent.

## 90-minute agenda
0–10 Welcome, conflict disclosures, decision authority and access check  
10–25 Issue and evidence landscape: what is known, unknown and contested  
25–45 Community priorities: round-robin and optional anonymous input  
45–65 Partnership model and roles: decision options  
65–80 Pilot readiness, risks and unresolved decisions  
80–90 Read back decisions, dissent, owners, dates and next steps

## Facilitator prompts
Who is missing? What alternative would the most affected residents favor? Which claim is evidence versus assumption? Who has authority to commit resources? Which participation requests require a separate process?

## Meeting record
Date, attendance/consent, accessibility services, information presented, decisions and votes where applicable, dissent, assigned owner, deadline, evidence needed and next meeting. Store only necessary personal data.
''',
'equity_framework.md':'''# Equity-centered selection and participation framework
## Principles
Prioritize community-defined needs; accommodate capacity constraints; compensate local knowledge; avoid extracting information without reciprocity; respect tribal sovereignty and community data governance.

## Two-track selection
**Need pathway:** screen burden/access indicators with community validation, then prioritize capacity investments.  
**Readiness pathway:** assess fiscal, operational, safeguarding and reporting capabilities; offer technical assistance for gaps rather than blanket exclusion.

## Accessibility and inclusion
Use plain-language multilingual material where needed, ADA-accessible convenings, non-digital response options, honoraria and varied meeting times. Collect only useful demographic variables with consent. Apply small-cell suppression to published reports (illustrative threshold: fewer than 10).

## Audit questions
Who defines success? Whose voices are missing? Does a weighting scheme penalize capacity-constrained communities? Are benefits and risks distributed fairly? Did input change any decisions? What appeals or feedback channel exists?
''',
'evaluation_plan.md':'''# Monitoring, evaluation and learning plan
**Design:** fictional observational pilot with baseline and repeated follow-up. No causal impact claims.

| Measure | Numerator / denominator | Illustrative target | Frequency |
|---|---|---|---|
| Household reach | Unique eligible households served | 600 | Monthly |
| Equity reach | Priority households served / all served | 60% | Monthly |
| Training completion | Completers / enrolled | 75% | Quarterly |
| Job retention | Placed participants employed at day 90 / all placed with known follow-up | 70% | Quarterly |
| Follow-up coverage | Observed follow-up / eligible | 80% | Quarterly |

## Data QA
Maintain source definitions, IDs, de-duplication rules, missingness codes, reporting timestamps, consent records and audit trails. Compare completion across subgroups; evaluate sensitivity to differential attrition. Apply confidentiality thresholds to disaggregated reports.

## Learning cadence
Monthly implementation checks, quarterly funder and community readouts, midpoint adaptation review, and final continuation/scale recommendation. Record decisions changed by evidence. Predefine evaluation questions and avoid retroactively portraying associative comparisons as impact.
''',
'message_house.md':'''# Strategic messaging and approval protocol
## Unifying narrative
Local partners are exploring ways to connect climate safety with economic opportunity; decisions must be grounded in resident priorities, equitable access and verified resources.

## Audience framing
**Residents:** “Help shape a proposed effort; participation is voluntary and decisions remain open.”  
**Foundations:** “A staged partnership can support community-informed readiness and transparent learning, subject to diligence.”  
**Agencies:** “Coordinate complementary services without promising new public appropriations.”  
**Employers:** “Explore safe, accessible, quality job pathways with clear worker protections.”

## Holding statement
“A group of prospective partners is exploring approaches to climate and economic resilience in California. No pilot sites or funding awards have been finalized. We will share confirmed decisions after local engagement and required reviews.”

## Controls
Draft owner → fact check → privacy/legal/partner review as applicable → client approval → distribution log. Never claim tribal endorsement, signed agreements, funding, jobs created, energy savings or measured health benefits without verified documentation.
''',
'methodology.md':'''# Methods, assumptions and provenance
This is a self-directed, AI-assisted fictional consulting simulation created by Michael Farzinpour, PhD. It was not commissioned by Freedman Consulting, the State of California, any agency or any foundation. No real organizations participated or committed funds.

## Data
240 wholly synthetic community rows, six regional labels, 40 rows per region. The burden, access gap, readiness and household numbers are randomly generated using Python seed 46. They do not represent real census tracts, communities, screening scores or survey outcomes. The index is an illustrative weighted average with editable user weights normalized to sum to one.

## Financial assumptions
$2.4M hypothetical envelope; 50% / 35% / 15% philanthropic/public/private illustrative mix. The expenditure shares sum to 100%; amounts are model assumptions, not actual awards.

## Scenarios
13 authored choices have one recommended response each for training purposes, not a validated professional competency assessment. Stakeholders, roles, meeting cadence, charter and plan are fictional. Scores and targets are illustrative.

## Public context
California Climate Adaptation Strategy https://www.climateresilience.ca.gov/  
California Jobs First https://www.labor.ca.gov/regional-investment-initiative/  
OEHHA CalEnviroScreen https://oehha.ca.gov/calenviroscreen/maps-data  
Cal OES Planning Guide https://www.caloes.ca.gov/office-of-the-director/operations/recovery-directorate/hazard-mitigation/state-mitigation-planning/ca-adaptation-planning-guide/  
California EDD https://labormarketinfo.edd.ca.gov/

Public sources supply general program context only, not numerical inputs for the simulation. Recheck current eligibility, source versions and legal requirements before operational use.
'''
}
for fn,txt in docs.items():(p/fn).write_text(txt)
with (p/'stakeholder_matrix.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['Partner','Role','Interest','Engagement','Cadence','Status'])
 w.writerows([['Community coalition','Co-chair','Resident priorities','Paid listening sessions','Monthly','Exploratory'],['County public health','Co-chair','Heat safety','Service mapping','Monthly','Exploratory'],['Workforce board','Implementer','Job pathways','Workforce planning','Biweekly','Exploratory'],['Employers','Private partner','Placements','Standards and conflict disclosures','Monthly','Conditional'],['Fictional foundation','Funder','Flexible investment','Grant diligence','Quarterly','Uncommitted'],['Tribal governments','Sovereign governments','Self-determined','Respect invitation and consultation','As requested','Not assumed'],['Housing nonprofit','Referral partner','Tenant support','Consent and referral protocol','Monthly','Exploratory']])
with (p/'workplan.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['ID','Milestone','Owner','Start month','End month','Dependency','Status'])
 w.writerows([['M1','Confirm scope','Consultant',1,1,'None','Draft'],['M2','Issue landscape','Research lead',1,2,'M1','Not started'],['M3','Engagement protocol','Co-chairs',1,3,'M1','Not started'],['M4','Working group launch','Consultant',2,3,'M2,M3','Not started'],['M5','Funding and agreements','Funder liaison',2,3,'M4','Not started'],['M6','Readiness gate','Steering group',3,3,'M5','Not started'],['M7','Pilot mobilization','Local leads',4,5,'M6','Not started'],['M8','Pilot delivery','Local leads',5,10,'M7','Not started'],['M9','Midpoint review','Evaluation lead',6,6,'M7','Not started'],['M10','Scale decision','Steering group',11,12,'M8,M9','Not started']])
with (p/'risk_register.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['Risk','Likelihood 1-5','Impact 1-5','Rating','Mitigation','Owner','Trigger'])
 w.writerows([['Unconfirmed funding',4,5,20,'Gated spend and executed agreements','Funder liaison','No agreement by month 3'],['Tokenistic engagement',3,5,15,'Honoraria, alternatives, co-chair decision rights','Community co-chair','Participation concerns'],['Data breach',2,5,10,'Minimize, aggregate, escalate','Data steward','Unauthorized data request'],['Weak job quality',3,4,12,'Minimum standards and worker feedback','Workforce lead','Employer disputes'],['Attrition bias',4,3,12,'Missingness audits and sensitivity tests','Evaluator','Follow-up under 80%'],['Schedule drift',3,3,9,'Dependency tracking and scope control','Consultant','Gate missed']])
with (p/'meeting_minutes.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['Meeting ID','Date','Agenda','Decision','Owner','Due','Status','Dissent'])
 w.writerow(['DRAFT-01','Not held','Review partnership charter','No decision yet','Community/public co-chairs','TBD','Template','Not applicable'])
HTML='''<!doctype html><html lang="en"><meta charset="utf-8"><title>Fictional client leadership briefing</title><style>body{margin:0;font-family:Arial,sans-serif;background:#e8eee9;color:#143b35}.slide{background:white;width:min(980px,94%);min-height:520px;margin:25px auto;padding:55px 65px;box-shadow:0 8px 24px #9996;box-sizing:border-box;page-break-after:always}h1{font-size:43px;line-height:1.1}h2{font-size:36px;color:#176b59}p,li{font-size:23px;line-height:1.45}.foot{font-size:13px;color:#60736b}strong{color:#176b59}@media print{.slide{width:100%;box-shadow:none;margin:0;min-height:95vh}}</style>'''
slides=[
('California resilience partnership','A fictional client decision briefing — independent portfolio work sample'),
('Decision request','Authorize a 90-day readiness and due-diligence phase, not unconditional implementation.'),
('Why this intersection matters','Extreme heat, housing insecurity, energy affordability, worker safety and economic opportunity can reinforce vulnerability.'),
('Evidence discipline','Use California Adaptation Strategy, California Jobs First, CalEnviroScreen and local listening. Preserve geography, versions and definitions.'),
('Community-defined success','Use paid participation, accessible convenings, alternative feedback and explicit consent. Avoid substituting composite indices for local voice.'),
('Partnership compact','Distinguish funder, agency, community and implementing roles. Document conflict rules, delegated authority and escalation.'),
('Sovereignty and trust','Tribal governments determine whether and how to participate; do not assume endorsement or treat consultation as a checkbox.'),
('Illustrative financing','$2.4M uncommitted assumption; 50% philanthropy, 35% public, 15% private. Verify eligibility and no double counting.'),
('90-day readiness roadmap','30 days: scope and landscape. 60 days: convenings and pipeline. 90 days: gate, agreements and pilot recommendation.'),
('Synthetic regional model','240 random records across six named regions. Weighting illustrates trade-offs only; it is not observed community need.'),
('Pilot safeguarding','Stage spending, protect resident data, check employer standards and maintain transparent decision records.'),
('Evaluation questions','Who was reached? Who benefited? Who was missed? Track denominators, attrition, equity and implementation fidelity.'),
('Risk and dependencies','Funding, representation, privacy, job quality, attrition and schedule each require explicit mitigation owners.'),
('Options to consider','Immediate rollout: fragile. Planning only: cautious. Gated pilots: balances learning, equity and accountability.'),
('Recommended next action','Approve planning work, identify co-chairs, reserve accessible engagement resources and schedule a 90-day gate.')
]
for i,(t,b) in enumerate(slides,1):HTML+=f'<article class="slide"><div class="foot">CALIFORNIA PHILANTHROPIC PARTNERSHIPS LAB 3.0 — FICTIONAL</div><h2>{i:02}. {t}</h2><p>{b}</p><p class="foot">Independent AI-assisted simulation · No real commitments or observed impact</p></article>'
HTML+='</html>'
(p/'client_briefing.html').write_text(HTML)
print(len(list(p.iterdir())), 'deliverables')
