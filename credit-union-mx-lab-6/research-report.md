# Credit Union Member Experience, Voice of the Member & Journey Transformation Analytics Lab 6.0
**Enterprise edition | Independent AI-assisted synthetic simulation | December 2026**

## Executive summary
The project asks how a fictional credit union could use member feedback and operational records to identify service friction, prioritize improvements and verify whether an intervention produces a measurable outcome. The analytical population consists of 60,000 synthetic service episodes from 20,000 distinct synthetic members, December 2024–November 2026. The 24-month dataset is not from Wescom or any institution. The generator deliberately introduces a digital-access deterioration during September–November 2026. Accordingly, the findings evaluate the analytical workflow, not actual member behavior.

The analysis retained 15,249 of 15,369 raw responses and identified 120 seeded defects. Across the synthetic episodes, NPS was +7.03, MSAT 69.51%, MES 5.09/7, friction 25.22% and first-contact resolution 87.38%. The highest friction journey was Fraud resolution (36.28%). 475 open complaints were overdue under fictional internal service targets. Leadership should prioritize risk-based review, validate measurement and investigate digital access before a controlled recovery pilot.

## Research design and measurement
The reproducible Python generator uses a fixed seed (602026), ten journeys, three regions and three channels. Each episode is assigned a member; each member appears at least once. Contact eligibility excludes opt-outs and uncontactable records and applies a 30-day rolling invitation cooldown; bounced invitations count toward the cooldown. Delivered invitations form the valid response-rate denominator. The response process deliberately depends on friction and channel, making response selection a methodological issue. QC applies declared precedence (not delivered, duplicate, incomplete, missing, range, speed), preserves the first valid response and retains an exclusion reason. The 120 seeded defects are mutually exclusive fixture cases, not comprehensive validation of production data. 

NPS = 100 × (promoters − detractors)/valid responses (9–10 promoters, 0–6 detractors). MSAT is 4–5 on a 1–5 scale; MES is mean ease 1–7, higher easier. NPS intervals use a normal approximation with the empirical variance of −1/0/+1 codes, MSAT Wilson intervals; both are descriptive approximations treating responses as independent despite repeated members. A production analysis should use clustered or design-based uncertainty. Dashboard suppresses NPS, MSAT and MES below 30 valid responses. Repeat-contact, escalation and exit outcomes are censored if 7, 14 or 30 days of follow-up are unavailable at Nov 30. Exit denotes a synthetic episode-level event, not a member churn rate. Complaint status is evaluated at Nov 30; 2/7-day internal targets are fictional and do not represent legally mandated deadlines.

## Journey transformation
Digital access friction was 19.14% before September versus 36.62% in September–November; NPS changed from +13.32 to -5.49. This contrast is descriptive and deliberately seeded. Review event instrumentation, case mix, verification steps, accessibility, and channel transitions. The service blueprint uses actual generated stage counts and average duration paired with proposed frontstage and backstage actions. Abandoned episodes omit resolution stage, not proof of a causal bottleneck. 

## Nonresponse and process monitoring
Post-stratify valid survey responses to delivered episodes by journey, channel and friction. Weighted NPS is +14.11; effective sample size 14669. Weighting cannot recover unobserved experiences, undelivered invitations, or nonignorable missingness. The baseline friction p-chart uses the first 12 months; repeated members and heterogeneous episodes limit the independence assumption. A three-month trailing mean provides a transparent forecasting benchmark; last-six-month MAE 1.49 percentage points, next-month scenario 28.33%. No causal or calibrated production forecast is asserted.

## Predictive validation
Train on episodes whose outcome windows mature by June 1, 2026; test on June–November episodes with mature outcomes. Only episode-close features are used, not future feedback or outcome information. Three logistic models are evaluated against training-prevalence baselines. The same member can occur in both periods: temporal validation is not member-disjoint. Before deployment, test generalization, calibration, subgroup performance, drift and adverse impact; do not use model outputs for credit decisions.

| Outcome | Train n | Test n | AUC | Brier | Baseline Brier |
|---|---:|---:|---:|---:|---:|
| repeat_7d | 44,751 | 14,554 | 0.711 | 0.112 | 0.124 |
| escalation_14d | 44,118 | 13,931 | 0.779 | 0.065 | 0.072 |
| exit_30d | 42,692 | 12,500 | 0.713 | 0.026 | 0.027 |

## Text analytics
TF-IDF plus multinomial logistic classification uses early-period synthetic feedback and a later-period holdout. Accuracy 95.97%, macro F1 0.940; confidence below .70 routes to human review (11.84% of holdout). Reference labels are generator-assigned, and repeated templates appear across periods; results measure fixture performance, not real NLP reliability. Sentiment is a heuristic based on topic/review route, not independently validated sentiment classification. Manual review and a novel-language test set are required before production.

## Business case and experiment
Scenario grid varies annual eligible episodes (10k–40k), assumed absolute repeat-contact reduction (3–8 points) and assumed avoided-contact cost ($12–$30), less $35k implementation cost. These assumptions are not validated financial inputs. For 20k episodes, 5 points and $20, gross modeled savings $20k, net −$15k. Service benefits may justify an intervention, but do not claim savings without measured cost reduction and capacity realization. A proposed member-randomized pilot targeting a 20% to 15% repeat-contact decrease needs 903 distinct members per arm before attrition, 1004 with 10% assumed loss. The 90-day plan is a readiness and conditional launch plan, not a completed experiment. Extend recruitment when insufficient; use intent-to-treat and security/accessibility guardrails.

## Public evidence and governance
The separately stored public-context register includes published NCUA aggregates, Census California broadband and CFPB complaint context. National assets, delinquency, broadband and complaint volumes cannot establish a credit union's service quality. No raw Call Report, CFPB microdata or ACS microdata were downloaded in this version. No proprietary Wescom data are used. The action register assigns fictional owners, due days and evidence gates; decisions remain with designated leaders and risk owners. UAT is a specification, not live Qualtrics or Medallia execution. The Power BI package is a proposed model and DAX companion, not a native PBIX. No personal execution by the portfolio owner has been verified.

## Reproducibility
Run `python build.py`, `python make_docs.py`, `python make_site.py`. The results include 55 executed SQL outputs and 77 automated pipeline assertions. The dashboard includes 24 modules and 48 scored decisions. Verify inputs and output hashes; all outcomes and costs are fictional. R companion is supplied, not executed if R is absent. Browser validation is separately recorded.

Wescom’s public About Us page reports 30 branches and more than 250,000 members (accessed December 14, 2026); these contextual disclosures are not used to generate or benchmark the fictional institution. https://www.wescom.org/about-us