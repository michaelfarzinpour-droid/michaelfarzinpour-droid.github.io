import json,csv
from pathlib import Path
p=Path(__file__).parent
# 12 competency groups, five original items each: question | correct answer | distractors | rationale.
groups=[
("Analytical reasoning",[
("Which statistic describes the middle ordered observation?","Median","Mean;Range;Variance","Median is the central ordered value."),
("Which statistic measures linear association?","Pearson r","Standard error;Median;Range","Pearson r measures linear association."),
("A score distribution has severe right skew. Which center is less affected by extremes?","Median","Mean;Maximum;Sum","Median is resistant to extreme scores."),
("A 95% confidence interval for a mean difference includes zero. What is supported?","The estimate is compatible with zero under the model","The groups are identical;The effect is large;The sample is invalid","An interval including zero does not prove equality."),
("Which procedure compares two independent means without assuming equal variance?","Welch t test","Paired t test;Chi-square goodness of fit;Spearman rank correlation","Welch adjusts for unequal group variances.")]),
("Research design",[
("What distinguishes a randomized experiment?","Random assignment to conditions","Large sample;Convenience recruitment;Anonymous survey","Random assignment helps balance confounders in expectation."),
("Which design follows the same respondents across time?","Longitudinal","Cross-sectional;Case-only snapshot;Ecological comparison","Repeated observations permit change analysis."),
("An observational coefficient remains significant after adjustment. What may be concluded?","Adjusted association, not necessarily causal","Proof of causation;No confounding;Perfect prediction","Adjustment cannot eliminate all alternative explanations."),
("Why reserve a holdout sample?","Evaluate generalization on unused observations","Increase training fit;Remove all measurement error;Guarantee fairness","Held-out data reduce optimistic in-sample assessment."),
("Which step should precede data collection?","Specify constructs, sampling and analysis plan","Select significant results;Delete inconvenient records;Choose passing score from group rates","Planning constrains post hoc choices.")]),
("Quantitative data quality",[
("A participant identifier appears twice. First step?","Inspect duplication rules and source records","Delete both automatically;Keep the highest score;Change ID","Trace cause before applying a documented rule."),
("What is a defensible missing-data report?","Counts, patterns and handling assumptions","Only final sample size;A claim missingness is random;Replace all values with zero","Missingness mechanisms affect interpretation."),
("What is the purpose of a codebook?","Define fields, values and derivations","Hide exclusions;Replace raw records;Rank applicants","Definitions support reproducibility."),
("A reported rate is 12/40. What is the denominator?","40","12;28;52","The denominator represents eligible observations."),
("What best prevents unnoticed changes in source data?","Versioned data snapshot and checksums","Rename columns randomly;Email an image only;Round all values","Versioning supports traceability.")]),
("Measurement concepts",[
("Reliability describes what property?","Consistency of scores","Legal compliance;Content coverage;Causal validity","Consistency is necessary but not sufficient for valid interpretation."),
("What is content evidence primarily based on?","Job-relevant coverage and SME review","Score distribution alone;Marketing claims;Candidate preference","Link content with representative work."),
("What does criterion-related evidence investigate?","Association with relevant performance criteria","Whether questions look attractive;Whether scores are normally distributed;Whether items are long","Criteria should reflect job performance."),
("A high alpha guarantees which conclusion?","None about validity by itself","Construct validity;Fairness;Unidimensionality","Alpha measures consistency under assumptions."),
("What does the standard error of measurement describe?","Approximate score uncertainty","Sampling error of group means;Cut score;Percent correct","SEM describes precision of individual scores.")]),
("Job analysis",[
("What is the initial basis for selecting an assessment?","Documented job tasks and competencies","A popular vendor;The prior exam length;The lowest cost","Job analysis establishes relevance."),
("Why assess entry-level necessity?","Distinguish prerequisites from trainable skills","Exclude new workers;Increase item counts;Avoid SMEs","Assess what is needed at entry."),
("Who should inform a representative job analysis?","Relevant incumbents and supervisors","Only a vendor;Only the hiring officer;Only applicants","Multiple qualified SMEs broaden coverage."),
("What should task ratings include?","Importance, frequency and entry necessity","Only favorite duties;Demographic preferences;Applicant scores","Task ratings support defensible linkages."),
("How should discrepant SME judgments be handled?","Document and investigate evidence","Average silently;Choose highest rank;Discard minority opinions","Reconciliation should be traceable.")]),
("Test construction",[
("Which item stem is clearest?","Which measure describes score consistency?","Which is not never unsuitable?;All good candidates know this, right?;What is your favorite method?","A focused stem limits irrelevant difficulty."),
("What is a plausible distractor?","An incorrect answer reflecting a common misconception","An obviously absurd option;A second correct answer;A cue to the key","Plausible distractors improve item quality."),
("What does an item blueprint map?","Competencies to item content and emphasis","Candidates to demographic groups;Scores to salaries;Raters to names","Blueprint coverage supports content evidence."),
("A negative corrected item-total correlation merits what?","Check key, wording and construct relevance","Immediately raise score;Ignore it;Select high scorers only","Negative discrimination may reveal item flaws."),
("What makes a work sample useful?","Representative tasks with standardized scoring","Unstructured impression;Unlimited unrelated prompts;Secret scoring","Representative work and scoring improve consistency.")]),
("Psychometrics",[
("In classical testing, item p is what?","Proportion answering correctly","p-value for a hypothesis;Item slope;Factor loading","Higher p indicates easier observed items."),
("Corrected item-total correlation excludes what?","The focal item from the total","All candidates;All difficult items;All group data","Avoid part-whole inflation."),
("In 2PL IRT, b is the ability at what probability?","0.50","0.10;0.90;1.00","At theta=b, the logistic argument is zero."),
("In 2PL IRT, greater a means what?","Steeper response curve","Higher cut score;More candidates;Lower reliability always","Slope describes discrimination."),
("Conditional SE is approximately what?","One divided by square root of information","Information squared;Raw score divided by n;Alpha minus one","More information implies lower conditional error.")]),
("Validity and evaluation",[
("Why separate development and validation samples?","Reduce evaluation optimism","Guarantee construct validity;Eliminate missingness;Increase p-values","Independent evaluation checks generalization."),
("What does factor analysis examine?","Covariance patterns among indicators","Only group means;Individual job eligibility;Exact score ranks","Factor models represent shared variation."),
("A criterion contains supervisor favoritism. What is the concern?","Criterion contamination","Perfect content validity;Score transformation;Random assignment","Irrelevant variation compromises criterion evidence."),
("What is a limitation of synthetic criteria generated from the same trait?","Association is built into the simulation","It proves job performance;It eliminates uncertainty;It guarantees transfer","A designed signal is not external validation."),
("An outcome differs after revising a test. What should follow?","Independent re-pilot and review","Declare causation automatically;Suppress prior results;Use only favorable metrics","Reassessment checks consequences and evidence.")]),
("Fairness and accessibility",[
("What is a four-fifths ratio screening comparison?","Lowest selection rate divided by highest","Group mean divided by n;Highest minus lowest raw score;Standard deviation","It is a screening signal, not a verdict."),
("A ratio above .80 establishes what?","No conclusion of fairness on its own","Full legal compliance;No item DIF;No accessibility issues","Other evidence and uncertainty matter."),
("Uniform DIF compares item responses after controlling what?","A matching ability proxy","Name;Application date;Unadjusted group total only","DIF compares conditional item performance."),
("Nonuniform DIF is modeled by which term?","Group by ability interaction","Group count alone;Intercept only;Item number","Interaction allows different slopes."),
("A request for accommodation should be handled how?","Through authorized process preserving construct access","Automatically deny;Share medical details with raters;Alter the key secretly","Protect accessibility and confidentiality.")]),
("Standard setting",[
("Modified Angoff asks judges to estimate what?","Probability a minimally qualified candidate answers correctly","Average incumbent salary;Applicant preference;Desired demographic ratio","Panel probabilities support a cut-score judgment."),
("Why define minimally qualified first?","Provide a common reference for panel judgments","Make all cut scores identical;Remove judgment;Hide rationale","Common definition improves interpretability."),
("What should a second Angoff round follow?","Independent first round and facilitated evidence review","Announcement of a desired pass rate;Deleting all disagreement;Candidate ranking","Document judgment revision transparently."),
("What does cut-score sensitivity show?","How decisions change at alternative thresholds","Proof of validity;The correct legal standard;True ability","Sensitivity reveals consequences."),
("Why not choose a cut solely for a desired group ratio?","It may undermine job-related rationale","It always increases validity;It replaces SME review;It guarantees fairness","Standard setting needs substantive evidence.")]),
("Rater calibration",[
("What should structured interview raters do first?","Score independently against anchors","Compare candidate names;Average before review;Discuss preferred applicant","Independent scoring reduces influence."),
("A two-point disagreement should prompt what?","Review observed evidence and anchor definitions","Automatic highest score;Delete original data;Prefer senior rater","Evidence-based reconciliation preserves accountability."),
("Weighted kappa accounts for what?","Chance agreement and severity of ordinal disagreement","Only exact agreement;Group mean;Test length","Weights represent distance between categories."),
("What is an anchored rubric?","Behavior examples tied to score levels","A list of applicant names;A single impression;A random ranking","Anchors operationalize scoring."),
("How should training improvement be evaluated?","Compare standardized calibration cases before and after","Assume improvement;Select only agreements;Change anchors without notice","Use comparable evidence and report limitations.")]),
("Governance and communication",[
("Who should authorize real operational release?","Designated HR, psychometric and legal reviewers","A dashboard alone;A simulated result;An applicant","Release needs accountable governance."),
("An item key is leaked. First response?","Secure records and escalate through incident protocol","Continue without documentation;Publish keys;Blame candidates","Contain the incident and assess impact."),
("What belongs in an appeals record?","Decision, evidence, version and authorized review","Unrelated medical data;Rumor;Only final score","Traceable evidence supports review."),
("How should a stakeholder interpret significant DIF?","Review signal requiring further investigation","Proof of intentional bias;Automatic disqualification;No action ever","Statistical evidence is not a causal determination."),
("Which communication best conveys research limitations?","State sample, assumptions, uncertainty and next steps","Claim universal validity;Omit caveats;Only cite alpha","Transparent limitations enable informed decisions.")])]
tasks=[];bank=[]
for i,(c,qs) in enumerate(groups):
 for j,(question,ans,wrong,why) in enumerate(qs):
  ix=i*5+j; opts=wrong.split(';'); pos=ix%4;opts.insert(pos,ans)
  bank.append(dict(id=f'I{ix+1:02}',competency=c,task=f'T{(i*2+j%3)%30+1:02}',question=question,A=opts[0],B=opts[1],C=opts[2],D=opts[3],key='ABCD'[pos],rationale=why))
names=['Clarify requested analysis','Identify decision owner','Document intake requirements','Design study protocol','Specify sampling frame','Prespecify analysis','Reconcile duplicate IDs','Check missingness','Version data dictionary','Define constructs','Select reliability metric','Map validity evidence','Interview incumbents','Observe critical behaviors','Rate job tasks','Build test blueprint','Write item stems','Review distractors','Estimate item quality','Fit item response model','Assess score precision','Review construct evidence','Check criterion relevance','Evaluate group-rate differences','Screen item DIF','Review accessibility','Facilitate standard setting','Calibrate raters','Document appeals and security','Present release recommendation']
for i,n in enumerate(names):tasks.append(dict(id=f'T{i+1:02}',task=n,competency=groups[min(i*12//30,11)][0],entry_need='Review required',method='Work sample' if i%3==0 else 'Structured interview' if i%3==1 else 'Knowledge test'))
# ensure item task linkage to task having relevant competency
for it in bank:
 candidates=[t['id'] for t in tasks if t['competency']==it['competency']];it['task']=candidates[(int(it['id'][1:])-1)%len(candidates)]
for fn,rows in [('item_bank.csv',bank),('job_tasks.csv',tasks)]:
 with (p/fn).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
(p/'instruments.js').write_text('const BANK='+json.dumps(bank)+';const TASKS='+json.dumps(tasks)+';')
(p/'instruments.json').write_text(json.dumps(dict(bank=bank,tasks=tasks)))
assert len(bank)==60 and len(tasks)==30 and len(set(i['question'] for i in bank))==60
