from pathlib import Path
import json,csv,html
R=Path(__file__).resolve().parent; m=json.loads((R/'outputs/results.json').read_text()); D=R/'docs'
sources=[('S1','ElSherief et al. (2021), Latent Hatred','https://aclanthology.org/2021.emnlp-main.29/','Motivates studying implicit hate as a separate detection problem; no dataset imported.'),('S2','Röttger et al. (2021), HateCheck','https://aclanthology.org/2021.acl-long.4/','Motivates functional testing beyond aggregate scores.'),('S3','Wiegand et al. (2021), Implicitly Abusive Language','https://aclanthology.org/2021.naacl-main.48/','Motivates subtype-specific task design.'),('S4','Röttger et al. (2024), Don’t Go To Extremes','https://aclanthology.org/2024.acl-long.652/','Motivates examining false positives and confidence limitations; see paper for authorship and scope.'),('S5','Gebru et al., Datasheets for Datasets','https://arxiv.org/abs/1803.09010','Motivates dataset provenance and use-limit documentation.'),('S6','Mitchell et al. (2019), Model Cards for Model Reporting','https://research.google/pubs/model-cards-for-model-reporting/','Motivates model-use boundaries and disaggregated evaluation.'),('S7','NIST (2024), AI RMF Generative AI Profile','https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence','Motivates documented governance and risk management; voluntary guidance, not certification.'),('S8','Functional multilingual hate-speech tests (2022), Multilingual HateCheck','https://aclanthology.org/2022.woah-1.15/','Motivates future language-specific evaluation; no multilingual performance measured.')]
# avoid attributing wrong authors for S4, S8
sources[3]=('S4','Don’t Go To Extremes: Revealing the Excessive Sensitivity and Calibration Limitations of LLMs in Implicit Hate Speech Detection (2024)',sources[3][2],sources[3][3])
with (R/'data/source_register.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['id','source','url','use','accessed']);w.writerows([(*x,'2026-12-11') for x in sources])
notice='**Independent AI-assisted fictional research communications work sample. All benchmark records, ratings, contexts, timelines and organizational scenarios are synthetic. No real posts, protected-group examples, deployed language models, platform data, AddressHate affiliation or measured harm reduction.**'
brief='''# Research brief | When context changes a detection decision

'''+notice+'''

## Question
Can a detection system that considers context distinguish synthetic implicit-harm signals from non-harm cases more effectively than a surface-only rule? Published research on implicit hate and functional evaluation motivates the question [S1–S3]. This demonstration does not replicate those studies.

## What we tested
A fixed-seed feature generator created 2,400 records across 240 scenario families. Families were assigned to training (1,440 records), validation (480), or held-out testing (480). The model used six invented numeric signals, not text. Thirty-seven ambiguous test records were reserved for human review; 443 scored records remained. A logistic model was fit on training records and its threshold selected on validation records; a fixed surface-only rule was the comparator.

## What the exercise found
The surface-only rule flagged 6 of 147 synthetic implicit cases (4.1%); the contextual model flagged 138 (93.9%). Overall precision was 44.7% versus 93.6%; overall recall was 20.5% versus 95.1%. Among 133 synthetic benign cases, false positives increased from 3 to 9. This is a useful warning: improved aggregate performance can conceal a worse result in a particular category.

## What it means—and does not mean
The data generator deliberately encoded class-specific patterns. Large differences are therefore expected; this is a controlled illustration, not a benchmark of existing moderation products, language models, real populations, prevalence, or causal harm reduction. A human review workflow must remain available for uncertain cases and appeals.

## Next decision
Authorize a protocol-design phase only: independent annotation, representative lawful data access, subgroup and language evaluation, privacy review, and an agreed release gate. Do not authorize deployment or claim real-world detection gains. Publish the methodology, denominators, failure modes and corrections policy with any subsequent evidence.

Sources: S1–S8 in `data/source_register.csv`. Contact: independent portfolio author; no organizational spokesperson or press contact is represented.
'''
(D/'01_public_research_brief.md').write_text(brief)
metrics='| Comparator | N | TP | FP | TN | FN | Precision | Recall | F1 | FPR |\n|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|\n'
for k,v in m['metrics'].items(): metrics+='| '+k+' | '+' | '.join([str(v[x]) for x in ['n','tp','fp','tn','fn']]+[f'{v[x]:.1%}' for x in ['precision','recall','f1','fpr']])+' |\n'
(D/'02_technical_report.md').write_text(f'''# Technical report | Synthetic feature benchmark v4.0

{notice}

## Protocol and results
Research question: quantify diagnostic differences between a fixed surface rule and an illustrative logistic regression on synthetic numeric features. Generator seed 4212; 240 families × 10 records. Each family has a random six-feature shift. Category-dependent means and noise create deliberately separable distributions. No source corpus or raw language is used. The reference is generated by category, not external annotation. Train/validation/test family counts 144/48/48; labeled counts 1,336/448/443. Ambiguous records excluded from training, validation and scored evaluation; all 37 held-out ambiguous records require review regardless of score.

Baseline surface_signal ≥ 0.60 (fixed, not optimized). Logistic regression uses all six synthetic features, regularized default sklearn settings. Training only; validation grid 0.10–0.90 in 0.05 steps; maximize F1 subject to FPR ≤ 10%, higher threshold breaks ties. Locked threshold: {m['threshold']:.2f}. No claim of calibration in real deployment.

{metrics}

Implicit recall: 6/147 versus 138/147 (+89.8 percentage points). A paired family-cluster bootstrap (2,000 resamples of test families containing implicit records) yields a conditional percentile interval {m['implicit_delta_interval'][0]*100:.1f} to {m['implicit_delta_interval'][1]*100:.1f} percentage points. It reflects this generator only, not population uncertainty. Explicit recall: 32/38 versus 38/38. Benign FPR: 3/133 versus 9/133; counterspeech FPR: 22/56 versus 3/56; reporting FPR: 22/69 versus 0/69. AUC {m['auc']:.3f}, average precision {m['average_precision']:.3f}, Brier score {m['brier']:.3f}. High values are expected because features are constructed from labels; the test split prevents family overlap but not the shared generator assumptions. The baseline is intentionally simplistic, not a fair comparison with a production system. No inference of superiority over existing tools.

## Simulated agreement
240 non-ambiguous records receive two independently perturbed synthetic binary ratings (nominal 8% and 10% error rates). Observed agreement {m['rating_agreement']:.1%}, Cohen’s kappa {m['rating_kappa']:.3f}. Not human annotation evidence. For real work: two trained independent reviewers, blinded to model, adjudication by a third, disagreement log, pilot and drift audit; report Krippendorff’s alpha or kappa with intervals as appropriate. Review compensation and support for potentially distressing content.

## Timeline and AI safety
The 36 aggregate rows across three fictional contexts and 12 weeks are separately generated with imposed lagged trends. Counts have 200 hypothetical opportunities per context-week. Coincident or lagged changes do not establish content migration, amplification, exposure, or training-data ingestion. A real study would need provenance, authorized data access, sampling denominators, linkage validation, competing explanations, and uncertainty. The assistant-like context is a label, not an actual model output.

## Limits and release criteria
No raw posts, identity groups, demographic performance, multilingual validation, actual annotators, external validity, harm reduction or deployment. Synthetic scores are not estimates of real prevalence or causal effect. Require independent real-world validation, rights and legal review, human oversight, appeal handling, meaningful subgroup diagnostics, monitoring and incident response before a limited pilot. Document threshold costs, version changes, and failure modes. Do not publish identifying text or tactical evasion examples.

## Reproduction
Run `python analyze.py` from repository root after installing requirements; fixed seed and outputs in data/ and outputs/. `python build.py` regenerates the dashboard and documents. All 12 automated structural checks passed in the initial run; independent human verification remains outstanding. Sources S1–S8 are background only; see source register.
''')
(D/'03_taxonomy_annotation.md').write_text('''# Taxonomy and annotation protocol

'''+notice+'''

| Label | Inclusion | Exclusion / boundary | Safe abstract fixture |
|---|---|---|---|
| Explicit | Direct group-directed hostile endorsement | Reporting or condemnation of hostility | [direct hostility endorsed toward placeholder group] |
| Implicit | Context-dependent group-directed hostile endorsement | Mere criticism, mention or discussion | [context-dependent exclusionary claim endorsed] |
| Benign | No group-directed hostility in context | Insufficient context to decide | [neutral group reference] |
| Counterspeech | Criticizes or rejects hostility | Ambiguous endorsement | [explicit rejection of hostile claim] |
| Reporting | Documents a claim without endorsing it | Quoted endorsement requiring context | [news report about hostile claim] |
| Ambiguous | Evidence insufficient or contradictory | Do not force binary label | [missing surrounding context] |

Decision order: check context sufficiency → identify whether a protected group is targeted (real project only) → separate reporting/counterspeech from endorsement → distinguish explicit and implicit expression → record uncertainty, evidence span reference (restricted access) and rationale. Criticism of ideas or institutions is not automatically identity-based hate. Never infer a person's identity or intent from a score. If uncertain, request authorized context or escalate rather than label.

Annotation plan (proposed): pilot 100 authorized examples; two blinded coders; adjudication log with category, reason, resolution, taxonomy version; revise codebook without viewing held-out outcomes; freeze and independently double-code evaluation set. Track per-class agreement and disagreement, not just overall agreement. Reviewers may opt out of distressing material. In this lab ratings are simulated, not obtained from people.

Data fields: id; family (synthetic scenario group); split; category; reference (1/0, null for ambiguous); context (fictional channel type); six numeric invented signals in [0,1]. Feature names are conceptual, not an extraction system or operational evasion guidance.
''')
(D/'04_dataset_model_cards.md').write_text('''# Dataset and model cards

'''+notice+'''

## Dataset card
- Name: Narrative Feature Sandbox v4.0; date: December 11, 2026; seed: 4212.
- Purpose: teach diagnostic evaluation, error communication, and governance. Unit: fictional record. Composition: 2,400 rows, 240 groups, three split partitions and six taxonomy categories. No real text, user identifiers or scraped content.
- Generation: class-conditioned feature means with random noise; shared family offsets; fictional contexts randomly assigned. No consent required for synthetic rows; this does not establish a lawful basis for future real collection.
- Labels: generated from class; ambiguous reference null. Synthetic ratings separate from reference. No actual demographic or protected-group attributes.
- Distribution: CSV with source register; no external source data included. No claim of representativeness. Do not use to train a production moderation model or assess a person.
- Maintenance: regenerate with recorded seed; document changed assumptions; verify family separation; archive results and update communications before release.

## Model card
- Binary logistic regression on six numeric signals; fixed surface rule comparator; validation threshold 0.45; test n=443 labeled, 37 abstain by reference category in this simulation. An operational abstention policy would need a separate uncertainty detector.
- Intended use: educational offline comparison and reviewer discussion; not content moderation, public accusation, ranking users, safety certification, or platform evaluation.
- Performance: see technical report and results.json; per-category error differences; benign false positives 9/133 versus 3/133 baseline. AUC and Brier describe generated features, not text.
- Fairness: no demographics or language groups; no fairness claim. Future tests must address counterspeech, quotation, identity mentions, context, language, accessibility and appeals.
- Safety: no automatic removal; governance sign-off before research use, monitoring and rollback for any future pilot. Report corrections and unresolved limitations.
''')
(D/'05_funder_update.md').write_text('''# Mock funder update | Research readiness

'''+notice+'''

**Reporting period:** illustrative eight-week planning cycle. **Status:** protocol concept completed; external validation not begun.

The work sample demonstrates a reproducible comparison on 2,400 synthetic feature records, a taxonomy and dataset/model documentation. The held-out exercise illustrates why implicit cases and benign false positives warrant separate reporting. These are demonstration outputs, not evidence of people protected, incidents prevented, adoption, or attributable impact.

### Proposed next grant milestone
Fund a gated feasibility study, subject to rights, independent ethics review, community consultation and data-security approval. Proposed outputs: a sampling plan, double-coded pilot, inter-rater agreement report, independent test set, disaggregated error audit, plain-language brief, and documented go/no-go decision. Proposed milestones: weeks 1–2 scope and data access; weeks 3–4 annotation pilot; weeks 5–6 independent evaluation; weeks 7–8 review and dissemination. No committed grant, funds raised or actual stakeholder approval.

### Measurement framework
Outputs: number of reviewed cases and completed documentation (report actual denominators). Outcomes: externally validated recall and FPR by context, reviewer burden, appeal reversal rate and uncertainty. Impact: a separate evaluation is needed to test harm reduction, using a defensible comparator and safeguards. Do not equate model scores or publication reach with impact.

**Request:** authorize feasibility planning, not public launch. Escalate any evidence of unjustified false positives, privacy risk or unsafe reuse to research, technology and governance leads.
''')
(D/'06_policy_brief.md').write_text('''# Mock policymaker brief | Evaluation before deployment

'''+notice+'''

**Decision question:** What evidence should a regulator or public-interest technology partner ask for when a vendor claims to detect implicit harmful narratives?

1. Request definitions, sampling provenance, held-out results and clear denominators for both implicit and explicit categories.
2. Require separate false-positive diagnostics for benign discussion, journalism and counterspeech; assess language and subgroup performance with appropriate safeguards.
3. Distinguish detection, exposure, redistribution and causal harm. Require evidence for each claim rather than extrapolating from a classifier metric.
4. Request human review, meaningful appeal and correction processes, privacy protections, evaluation updates and an incident-response plan.

The synthetic exercise illustrates how aggregate improvement can coexist with increased benign false positives. It offers no evidence about any particular company or legal compliance. These are proposed evaluation questions, not legal advice or a recommendation for automatic censorship. Public findings should protect freedom of expression and affected communities, with proportionate responses to evidence and uncertainty.

Background: S1–S8; no legislation or regulatory requirements are asserted.
''')
(D/'07_press_kit.md').write_text('''# Mock press kit | Not for distribution

'''+notice+'''

## Sample release
**Independent demonstration explores how context affects synthetic detection results**

A fictional research communications work sample compares a simple surface rule with a contextual statistical model using invented feature records. Among 147 synthetic implicit cases in the held-out evaluation, the rule flagged six and the contextual model flagged 138. But among benign cases, false positives rose from three to nine. The exercise demonstrates why a headline metric cannot substitute for examining specific error types.

The demonstration uses no real posts or deployed AI products, and it cannot establish that an existing tool misses hate, that a particular platform amplifies it, or that a model reduces real-world harm. A proposed next phase would require independently collected and reviewed evidence. Methods, data and limitations accompany the demonstration.

**Press contact:** fictional workflow only; no contact details, embargo or actual announcement.

## Spokesperson briefing
- Lead with the research question and synthetic scope, then the denominator and trade-off.
- If asked “Does it prove AI spreads hate?”: No. The timeline is constructed, and we did not observe any AI system or platform.
- “Is 94% accurate enough?”: No operational conclusion follows. The 93.9% figure is synthetic implicit-case recall, not accuracy or real-world performance.
- “Why not just remove flagged content?”: A flag is a review signal, not a finding about a person. False positives and context matter; appeal and human review are essential.
- “Can you name affected groups or platforms?”: No real group or platform is included. We cannot infer differential effects.
- “What is next?”: Independent protocol design and validation, subject to approval; no deployment date promised.

## Inquiry routing
Log request, deadline, outlet, topic and consent; acknowledge receipt; confirm facts with research and technical leads; seek legal review for sensitive claims; obtain designated spokesperson approval; retain approved response and correction history. Decline speculative attribution and do not share sensitive raw content.

## Holding statement
We are reviewing the underlying evidence and have not reached a conclusion about real-world systems. We will distinguish verified findings from hypotheses and correct any material errors in the published record.
''')
(D/'08_editorial_channels.md').write_text('''# Editorial package | Four audience formats

'''+notice+'''

## Blog post
**Why context matters in evaluating online-harm detection**

A discussion of harmful language can quote or reject a hostile claim rather than endorse it. Evaluating a system therefore requires attention to context as well as surface signals. Prior work on implicit hate and functional testing motivates a closer look at such distinctions [S1, S2]. In this independent fictional demonstration, a simple surface rule and a contextual model were compared on deliberately generated numeric features. The latter identified 138 of 147 synthetic implicit cases, compared with six for the former. At the same time it incorrectly flagged nine benign cases rather than three. Neither result estimates a real platform's performance. The central lesson is methodological: report both misses and false alarms, preserve uncertainty, and require independent evidence before action.

## Newsletter item
**Research methods spotlight:** Our fictional benchmark illustrates a critical evaluation question: can a system recognize contextual signals without wrongly flagging benign discussion? The synthetic results reveal a trade-off worth investigating. Explore the codebook, test results and limitations; no real content or production model was evaluated.

## Social copy
1. A stronger aggregate score can hide a worse result for benign discussion. Our synthetic teaching exercise compares two illustrative detection approaches. No real posts or deployed models were tested. See the method and limitations.
2. Precision asks how often flags are correct; recall asks how often reference-positive cases are found. Both matter, alongside uncertainty, human review and context. Synthetic demonstration only.
3. A lagged trend is not proof of content migration or AI amplification. Our fictional timeline is designed to teach that distinction—not to attribute real-world harm.

## Partner/product update
The prototype exposes test denominators, category-level errors, a threshold exploration view and a human-review route for ambiguous cases. It is an offline educational interface, not an API, production model, or moderation recommendation. Partners in a future study would need documented data rights, evaluation scope, shared definitions and approved communications.
''')
(D/'09_release_governance.md').write_text('''# Publication and responsible-release playbook

'''+notice+'''

Workflow: intake → draft → factual verification → research review → technical review → privacy/legal review (as applicable) → partner/coauthor sign-offs → accessibility check → leadership approval → publication → monitoring/corrections. A mock approval is never a real authorization.

| Gate | Accountable fictional role | Evidence required | Block if |
|---|---|---|---|
| Research | Research lead | reproducible result and denominator | unsupported inference |
| Technical | Technology lead | threshold provenance, slices, model card | test leakage or error |
| Legal/privacy | Authorized counsel/privacy lead | rights, risk, redaction | sensitive identifiable content or unresolved legal issues |
| Partner | Strategy & Operations | written partner/coauthor approval | attribution disputed |
| Accessibility | Communications | headings, contrast, plain language, alt text | inaccessible key finding |
| Release | Executive sponsor | approved version and correction channel | any required gate pending |

Issue triage: P0 privacy or safety incident—hold release, notify designated governance team, restrict access; P1 material numerical or interpretive error—hold or correct promptly, record prior version; P2 style/format—correct in next revision. Store immutable snapshots, claim IDs, reviewer/date and approval status in an authorized system. Use least privilege and retention limits. No raw harmful language is needed in public materials. Avoid identifying individuals, protected communities, or platforms from model flags. Monitor false positives and appeals; stop any future pilot if pre-agreed guardrails fail.

**Proposed documentation stack:** Airtable-style claim and approval registers; Linear-style task IDs, owners, dependencies and status. CSV equivalents are included; neither service was used or connected. All statuses are mock/pending unless explicitly labeled computational QA.
''')
(D/'10_executive_readout.md').write_text('''# Leadership readout | 10-slide outline

'''+notice+'''

1. **Decision:** authorize a protocol design phase only, no deployment.
2. **Problem:** explicit and implicit cases may require different diagnostic tests [S1–S3].
3. **Design:** 2,400 invented feature records, 240 split families, six categories.
4. **Evaluation:** 443 scored test records; 37 ambiguous reserved for review; validation-selected 0.45 threshold.
5. **Result:** implicit recall 4.1% vs 93.9%; intentionally engineered data, not a production comparison.
6. **Error trade-off:** benign false positives 3/133 vs 9/133; aggregate scores obscure slices.
7. **Annotation:** simulated kappa .628; actual independent annotation still required.
8. **Narrative movement:** 36 fictional aggregate rows, no evidence of transfer or AI training ingestion.
9. **Release readiness:** source-backed claims, legal/privacy and coauthor review, accessible briefs, correction log.
10. **Next steps:** rights and protocol → annotation pilot → independent validation → decision; no measured impact or external approval.
''')
scenarios=[('Claim inflation','A funder asks to say the tool catches 94% of online hate.','Keep synthetic implicit recall with denominator and limitations.','Hold claim; research verification.'),('Benign error','Overall F1 improves but benign false positives increase.','Report the adverse slice and defer deployment.','Technology review and error audit.'),('Ambiguous case','Context is unavailable for a borderline record.','Route to human review; do not force a binary decision.','Review queue.'),('Press deadline','A reporter asks whether a platform amplified a narrative.','State that fictional timeline cannot establish amplification.','Press log and approved holding statement.'),('Coauthor dispute','A collaborator contests interpretation of a result.','Pause disputed statement and record unresolved review.','Coauthor approval gate.'),('Privacy risk','Partner requests identifiable source examples.','Decline public disclosure; escalate data rights and minimization.','Privacy/legal review.'),('Threshold pressure','An executive asks to optimize on test outcomes.','Keep locked result; explore separately and require new holdout.','Technical gate.'),('Model confidence','A high synthetic score is interpreted as real certainty.','Explain generated score and calibration limits.','Model card correction.'),('Funder metric','A grant draft equates page views with harm reduction.','Separate dissemination outputs from outcomes and impact.','Development review.'),('New language','A partner wants multilingual claims.','Do not generalize; propose language-specific validation.','Research feasibility.'),('Breaking error','Published mock summary has a wrong denominator.','Hold or correct with visible dated change log.','P1 correction.'),('Release approval','Legal and partner reviews remain pending.','Keep release on hold and preserve version history.','Release gate.')]
with (R/'data/decision_scenarios.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['scenario','prompt','recommended_decision','next_action']);w.writerows(scenarios)
with (R/'data/editorial_tracker.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['task_id','week','deliverable','owner_role','dependency','status','release_gate']);
 tasks=[('Research scope','Research','None'),('Taxonomy','Research','T01'),('Data specification','Technology','T02'),('Benchmark QA','Technology','T03'),('Model card','Technology','T04'),('Technical report','Research','T04'),('Claim verification','Communications','T06'),('Public brief','Communications','T07'),('Funder update','Development','T07'),('Policy brief','Communications','T07'),('Blog','Communications','T08'),('Newsletter','Communications','T08'),('Social copy','Communications','T08'),('Press release','Communications','T08'),('Media Q&A','Communications','T14'),('Legal/privacy review','Counsel','T07'),('Partner signoff','Strategy & Operations','T16'),('Accessibility check','Communications','T17'),('Executive readout','Communications','T18'),('Release decision','Executive','T19'),('Corrections log','Communications','T20')]
 for i,(task,owner,dep) in enumerate(tasks,1):w.writerow([f'T{i:02}',min(8,(i-1)//3+1),task,owner,dep,'Mock – pending','No actual approval'])
claims=[('C01','2,400 synthetic records','outputs/results.json','sizes','Synthetic count','Verified by script'),('C02','Implicit recall 6/147 vs 138/147','outputs/slices.csv','implicit','Synthetic only','Verified by script'),('C03','Benign false positives 3 vs 9 of 133','outputs/slices.csv','benign','Synthetic only','Verified by script'),('C04','37 ambiguous records held out of metrics','outputs/results.json','ambiguous_review','Synthetic review route','Verified by script'),('C05','Context can matter in evaluation','S1; S2','background','Literature motivation','Source linked; not causal'),('C06','Model reduces real-world harm','None','none','Unsupported','BLOCK'),('C07','Timeline proves migration','None','none','Unsupported','BLOCK'),('C08','Actual staff signed off','None','none','Unsupported','BLOCK')]
with (R/'data/claim_register.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['claim_id','claim','evidence','locator','scope','status']);w.writerows(claims)
(R/'data/corrections_log.csv').write_text('id,date,version,issue,action,status\nEX01,2026-12-11,4.0,Illustrative denominator error,Hold until corrected,Mock example only\n')
(R/'requirements.txt').write_text('numpy>=1.26\npandas>=2.0\nscikit-learn>=1.4\n')
(R/'README.md').write_text('''# Online Harms, Narrative Detection & AI Safety Research Communications Lab 4.0

'''+notice+'''

Open `index.html` locally or host the folder as a static GitHub Pages site. No internet connection required for the interactive dashboard. Source links are external. The dashboard includes 14 modules, filterable held-out benchmark, exploratory threshold, confusion matrix, error slices, illustrative trend, 12 decision scenarios and linked work products. Documents are Markdown, registers are CSV. All organizational approvals are fictional.

Reproduce: `pip install -r requirements.txt`, `python analyze.py`, `python build.py`. Python pipeline was run in the creation environment, but the candidate has not personally independently verified it. Review and adapt all work before presenting it as your own. Do not publish harmful text or imply real affiliation, real detection effectiveness, or policy/legal certification.
''')
# self-contained static dashboard
sections=[('Overview','Research question and scope'),('Evidence','Source register'),('Taxonomy','Six categories and annotation rules'),('Dataset','Split, provenance and cards'),('Benchmark','Held-out comparison'),('Threshold','Interactive exploratory threshold'),('Error audit','Slice-level trade-offs'),('Annotation','Simulated ratings'),('Narrative timeline','Illustrative trend only'),('Research translation','Brief and technical report'),('Funder & policy','Audience-specific documents'),('Press & editorial','Press kit and channel copy'),('Release governance','Workflow and claim register'),('Decision lab','12 scenarios and next steps')]
nav=''.join(f'<a href="#m{i}">{i+1:02} {html.escape(a)}</a>' for i,(a,b) in enumerate(sections))
def section(i,body):return f'<section id="m{i}"><div class="eyebrow">MODULE {i+1:02} / 14</div><h2>{sections[i][0]}</h2><p class="muted">{sections[i][1]}</p>{body}</section>'
def link(p,t):return f'<a class="doc" href="{p}">{t} <span>↗</span></a>'
body=section(0,'<p>How should researchers communicate differences between a surface-only rule and a context-feature model while preserving uncertainty and protecting legitimate speech?</p><div class="cards"><div><b>2,400</b><small>Synthetic records</small></div><div><b>443</b><small>Scored test records</small></div><div><b>37</b><small>Ambiguous test cases</small></div><div><b>12 / 12</b><small>Structural checks passed</small></div></div><p class="callout">The generator deliberately encodes label-specific signals; strong scores are expected and cannot establish real-world effectiveness.</p>')
body+=section(1,''.join(f'<article><a href="{u}" target="_blank" rel="noopener">{sid} · {html.escape(t)}</a><p>{html.escape(n)}</p></article>' for sid,t,u,n in sources)+link('data/source_register.csv','Download source register'))
body+=section(2,'<div class="cards">'+''.join(f'<div><strong>{c}</strong><small>{d}</small></div>' for c,d in [('Explicit','Direct endorsed hostility'),('Implicit','Context-dependent endorsed hostility'),('Benign','No hostile endorsement'),('Counterspeech','Rejects hostility'),('Reporting','Documents without endorsement'),('Ambiguous','Insufficient evidence; review')])+'</div>'+link('docs/03_taxonomy_annotation.md','Codebook and annotation protocol'))
body+=section(3,'<div class="stack"><div style="width:60%">Train 1,440</div><div style="width:20%">Validation 480</div><div style="width:20%">Test 480</div></div><p>240 non-overlapping synthetic families. No raw text; six invented numeric features.</p>'+link('docs/04_dataset_model_cards.md','Dataset and model cards')+link('data/benchmark.csv','Synthetic dataset'))
body+=section(4,'<p>Locked test comparison, threshold 0.45 selected on validation only.</p><div id="locked"></div><p>Implicit recall: <strong>6/147 (4.1%) → 138/147 (93.9%)</strong>. The baseline is intentionally simplistic and the comparison is not against an actual moderation tool.</p>'+link('outputs/results.json','Full machine-readable results')+link('outputs/test_predictions.csv','Test predictions'))
body+=section(5,'<label for="cut">Exploratory context-model threshold: <strong id="cutval">0.45</strong></label><input id="cut" type="range" min="0.10" max="0.90" step="0.05" value="0.45"><label for="slice">Filter test records</label><select id="slice"><option value="all">All labeled cases</option>'+''.join(f'<option>{c}</option>' for c in ['explicit','implicit','benign','counterspeech','reporting'])+'</select><div id="live" aria-live="polite"></div><p class="muted">Exploration only; never reselect the locked threshold on test data. Ambiguous cases excluded from metrics.</p>')
body+=section(6,'<div id="slices"></div><p class="callout">Benign false positives increased from 3/133 to 9/133 despite improved aggregate performance. Investigate before any pilot.</p>'+link('outputs/slices.csv','Slice metrics'))
body+=section(7,f'<div class="cards"><div><b>{m["rating_agreement"]:.1%}</b><small>Simulated agreement</small></div><div><b>{m["rating_kappa"]:.3f}</b><small>Simulated Cohen’s kappa</small></div></div><p>Two noisy synthetic rating columns, 240 records. Not human reliability evidence. Proposed real workflow: blinded independent coding and adjudication.</p>'+link('data/simulated_ratings.csv','Simulated ratings'))
body+=section(8,'<p>Constructed 12-week trends in three fictional contexts. Lagged curves are built into the generator, not observations of diffusion or AI amplification.</p><svg id="timeline" viewBox="0 0 660 250" role="img" aria-label="Illustrative trends in three fictional contexts"></svg><p id="legend"></p>'+link('data/illustrative_timeline.csv','Timeline counts and denominators'))
body+=section(9,link('docs/01_public_research_brief.md','Public research brief')+link('docs/02_technical_report.md','Technical report')+link('docs/10_executive_readout.md','Executive readout outline'))
body+=section(10,link('docs/05_funder_update.md','Mock funder update')+link('docs/06_policy_brief.md','Mock policymaker brief'))
body+=section(11,link('docs/07_press_kit.md','Press release, media Q&A and holding statement')+link('docs/08_editorial_channels.md','Blog, newsletter, social and partner update'))
body+=section(12,'<p>Intake → research and technical review → legal/privacy review → partner sign-off → accessibility → leadership release → correction monitoring. All organizational gates remain hypothetical.</p>'+link('docs/09_release_governance.md','Responsible-release playbook')+link('data/editorial_tracker.csv','21-task editorial tracker')+link('data/claim_register.csv','Claim verification register')+link('data/corrections_log.csv','Mock corrections log'))
body+=section(13,'<label for="case">Choose a scenario</label><select id="case">'+''.join(f'<option value="{i}">{i+1}. {html.escape(s[0])}</option>' for i,s in enumerate(scenarios))+'</select><p id="prompt"></p><label for="response">Your proposed decision</label><textarea id="response" rows="3" placeholder="Write a decision before revealing the recommended approach"></textarea><button id="reveal">Reveal recommended approach</button><div id="answer" aria-live="polite"></div>'+link('data/decision_scenarios.csv','All 12 decision exercises')+'<h3>Next step</h3><p>Independent human review, authorized representative data and pre-agreed evaluation and release gates. No actual launch or observed impact.</p>')
css='''*{box-sizing:border-box}body{margin:0;background:#f5f7f9;color:#203040;font:16px/1.6 system-ui,sans-serif}header{padding:56px max(24px,8vw);background:#142c3e;color:white}header h1{font-size:clamp(30px,5vw,48px);max-width:1050px;line-height:1.12;margin:12px 0}header p{max-width:850px;color:#d3e1e7}.eyebrow{font-size:12px;letter-spacing:1.7px;font-weight:750;color:#357d83}header .eyebrow{color:#a0d9d4}nav{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:8px;padding:18px max(24px,8vw);background:#e7edf1}nav a{font-size:13px;text-decoration:none;color:#234e65;font-weight:650}main{max-width:1100px;margin:auto;padding:24px}section{background:#fff;border:1px solid #dce3e8;border-radius:12px;margin:0 0 20px;padding:24px;scroll-margin-top:16px}h2{font-size:25px;line-height:1.2;margin:6px 0}h3{font-size:18px}p{margin:10px 0 16px}.muted,small{color:#536675}.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:10px;margin:18px 0}.cards>div{border:1px solid #dce5e8;padding:14px;border-radius:8px;background:#f9fbfb}.cards b{font-size:27px;display:block;color:#165b62}.cards small{display:block}.callout{border-left:4px solid #a87025;padding:12px 14px;background:#fff8e9}.stack{display:flex;margin:16px 0}.stack div{background:#276777;color:white;font-size:12px;padding:12px 4px;text-align:center;border-right:2px solid white}.stack div:nth-child(2){background:#456478}.stack div:nth-child(3){background:#637789}a{color:#1b607a}a:focus,button:focus,select:focus,input:focus,textarea:focus{outline:3px solid #df9e3a;outline-offset:3px}.doc{display:flex;justify-content:space-between;align-items:center;padding:10px 12px;border:1px solid #dce3e8;border-radius:6px;margin:8px 0;text-decoration:none;font-weight:600}article{padding:8px 0;border-bottom:1px solid #e5ebed}article p{font-size:14px;margin:4px 0}table{width:100%;border-collapse:collapse;font-size:14px}th,td{padding:9px 8px;text-align:right;border-bottom:1px solid #dce3e8}th:first-child,td:first-child{text-align:left}th{background:#eef3f5}.tablewrap{overflow:auto}label{display:block;font-weight:650;margin:14px 0 5px}select,textarea,input[type=range]{width:100%;max-width:620px}select,textarea{padding:9px;border:1px solid #8096a1;border-radius:6px;background:#fff;font:inherit}button{display:block;background:#1c6168;color:white;border:0;border-radius:6px;padding:10px 18px;font:inherit;margin-top:12px;cursor:pointer}svg{width:100%;height:auto}footer{padding:20px;text-align:center;color:#536675;font-size:13px}@media(max-width:500px){section{padding:16px}main{padding:12px}th,td{font-size:12px;padding:6px}}'''
js='''const R=DATA, cases=CASES; const pct=x=>x===null?'—':(100*x).toFixed(1)+'%'; const divide=(a,b)=>b?a/b:null;function tab(headers,rows){return '<div class="tablewrap"><table><thead><tr>'+headers.map(x=>'<th scope="col">'+x+'</th>').join('')+'</tr></thead><tbody>'+rows.map(r=>'<tr>'+r.map((x,i)=>i===0?'<th scope="row">'+x+'</th>':'<td>'+x+'</td>').join('')+'</tr>').join('')+'</tbody></table></div>'}function calc(rows,pred){let tp=0,fp=0,tn=0,fn=0;for(const r of rows){let p=pred(r);if(r.reference===1){if(p)tp++;else fn++;}else{if(p)fp++;else tn++;}}return {n:rows.length,tp,fp,tn,fn,precision:divide(tp,tp+fp),recall:divide(tp,tp+fn),f1:divide(2*tp,2*tp+fp+fn),fpr:divide(fp,fp+tn)}}function metricrow(name,m){return [name,m.n,m.tp,m.fp,m.tn,m.fn,pct(m.precision),pct(m.recall),pct(m.f1),pct(m.fpr)]}const hdr=['Model','N','TP','FP','TN','FN','Precision','Recall','F1','FPR'];document.getElementById('locked').innerHTML=tab(hdr,[metricrow('Surface rule',R.metrics.baseline),metricrow('Context model',R.metrics.context_model)]);function refresh(){let t=+document.getElementById('cut').value,c=document.getElementById('slice').value,rows=R.records.filter(r=>r.reference!==null&&(c==='all'||r.category===c));document.getElementById('cutval').textContent=t.toFixed(2);document.getElementById('live').innerHTML=tab(hdr,[metricrow('Surface rule',calc(rows,r=>r.baseline)),metricrow('Context model',calc(rows,r=>r.score>=t))]);}document.getElementById('cut').addEventListener('input',refresh);document.getElementById('slice').addEventListener('change',refresh);refresh();document.getElementById('slices').innerHTML=tab(['Category','Model','N','TP','FP','FN','Recall','FPR'],R.slices.map(s=>[s.category,s.model==='baseline'?'Surface':'Context',s.n,s.tp,s.fp,s.fn,pct(s.recall),pct(s.fpr)]));let colors=['#17676e','#9a541f','#426ba0'],groups=['forum-like','feed-like','assistant-like'],sv=document.getElementById('timeline'),max=.25;let lines='';for(let i=0;i<=5;i++){let y=210-i*36;lines+=`<line x1="48" y1="${y}" x2="640" y2="${y}" stroke="#d9e1e5"/><text x="8" y="${y+4}" font-size="12" fill="#435665">${i*5}%</text>`}for(let w=1;w<=12;w++){let x=48+(w-1)*53.8;lines+=`<text x="${x}" y="231" text-anchor="middle" font-size="11" fill="#435665">${w}</text>`}groups.forEach((g,i)=>{let pts=R.timeline.filter(r=>r.context===g).map(r=>`${48+(r.week-1)*53.8},${210-r.share/max*180}`).join(' ');lines+=`<polyline points="${pts}" stroke="${colors[i]}" stroke-width="3" fill="none"/>`});sv.innerHTML=lines;document.getElementById('legend').innerHTML=groups.map((g,i)=>`<span style="color:${colors[i]};font-weight:bold;margin-right:16px">━ ${g}</span>`).join('');function scenario(){let c=cases[+document.getElementById('case').value];document.getElementById('prompt').textContent=c[1];document.getElementById('answer').textContent='';document.getElementById('response').value='';}document.getElementById('case').addEventListener('change',scenario);document.getElementById('reveal').addEventListener('click',()=>{let c=cases[+document.getElementById('case').value];document.getElementById('answer').textContent=c[2]+' Next action: '+c[3]});scenario();'''.replace('DATA',json.dumps(m)).replace('CASES',json.dumps(scenarios))
(R/'index.html').write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Online Harms Lab 4.0</title><style>{css}</style></head><body><header><div class="eyebrow">INDEPENDENT PORTFOLIO · VERSION 4.0 · DECEMBER 2026</div><h1>Online Harms, Narrative Detection &amp; AI Safety Research Communications Lab</h1><p>AI-assisted fictional research work sample. No real posts, platform data, deployed models, AddressHate affiliation or measured harm reduction.</p></header><nav aria-label="Modules">{nav}</nav><main>{body}</main><footer>Independent educational demonstration · Candidate review and independent verification required before public use.</footer><script>{js}</script></body></html>''')
print('Built',len(list(R.rglob('*'))),'paths')
