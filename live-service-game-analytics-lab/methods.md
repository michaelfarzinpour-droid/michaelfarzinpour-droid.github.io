# Project Astral Harbor — Methods & metric contract, v2.0
Independent fictional game; AI-assisted synthetic data, not commissioned research. Seed 42. 12,000 players, 414,304 events; relative days 0–30, signup calendar days 0–13. All players observed for the full period.

## Entity relationship & lineage
players (PK player_id) 1 → many events (composite key player_id, day_since_signup, event). Player ID is synthetic; no PII. generate.py creates raw CSVs and runs SQLite queries; analyze.py produces player-level features, holdout predictions, aggregate dashboard data and Excel workbook. The browser reads data.js and advanced.js.

| Field | Type | Meaning |
|---|---|---|
| player_id | integer | unique artificial player |
| region | category | NA, Europe, Asia |
| platform | category | PC, Mobile, Console |
| variant | category | randomly assigned tutorial |
| signup_day | integer | calendar day 0–13 |
| day_since_signup | integer | 0–30 |
| event | string | signup, session, session_minutes, tutorial_complete, first_quest, guild_join, level_attempt, level_clear, crash, live_event_join, purchase |
| amount | numeric | USD for purchase, minutes for session_minutes, zero otherwise |

## Metric definitions
Exact-day retention = distinct cohort members with session on day d / eligible signups. D30 absence is not permanent churn. Calendar DAU = distinct sessions on calendar day; MAU = distinct players in trailing 30 days; final-day ratio suffers differential observation. ARPU = 31-day gross purchase revenue / signups; ARPPU = gros​s per unique payer; ARPDAU = revenue / summed active player-days. No refunds, taxes or FX. Onboarding stages are nested by construction; production requires ordering by event timestamps. Live-event windows restrict eligibility to signup days 0–6; pre/post confounded by aging.

## Experiment plan
Random assignment of tutorial B vs control. Primary endpoint day-0 completion, ITT denominator all assigned. Absolute difference, unpooled normal 95% CI. Plan equal allocation, two-sided alpha .05 and power .80; sample size assumes 60% baseline, no attrition. Guardrails D7 return and crash rate; descriptive only, not powered noninferiority. Check assignment ratios and balance, predefine guardrail thresholds, analyze once at planned sample size. Seeded effects do not generalize to actual games.

## Inactivity model
Features from days 0–6: sessions, minutes, clears, tutorial completion, day-0 crash. Target: no sessions in days 15–30. Stratified 70/30 split, scaler fit only on train, logistic regression. Report ROC AUC, Brier score, confusion matrix, calibration and prevalence. Random rather than chronological split, synthetic label and limited features; not deployable. K-means uses three standardized early features, 3 clusters, sampled silhouette; exploratory.

## Cloud specification / acceptance criteria
Ingest immutable game SDK event IDs to object storage; schema registry, dedupe, partition event date, watermark late data. Warehouse dimensions player/context and assignment; facts event/session/purchase; certified semantic definitions. RBAC, encryption, consent, deletion and retention. Daily freshness and null checks, reconciliation to source totals, cohort maturity, duplicate and orphan flags. Product owner signs metric contract; engineering validates instrumentation; design reproduces issues; live ops owns remediation rollout. No cloud resources provisioned, no live AI. Check generated narratives against counts, definitions and uncertainty; reject causal claims unsupported by design.

## Reproduce
Run Python 3 generate.py, then analyze.py (pandas, numpy, scikit-learn, openpyxl). SQL workbench uses executed preset queries; not arbitrary SQL execution. Excel has filterable worksheets and a native chart, no native PivotTables. Tableau handoff is a draft workbook template and extract; not opened in Tableau Desktop. Reconnect the CSV and validate fields, filters, rendering before use.
