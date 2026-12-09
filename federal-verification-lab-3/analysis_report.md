# Management analysis | Version 3.0
## Decision
Hold the seeded candidate build. The corrected Python model passes all 60 fixtures, so advance only to independent interface review and authorized process validation, not deployment. The fictional pilot is not evidence of USCIS performance.

## Design
Deterministic seed 343030; 24 weeks, 75 rows per program/team/week, two program labels and two teams. Weeks 1–12 baseline; 13–24 pilot period. Prompt active only in Team B in the second half. Input issue probability is generated as 15% baseline/comparison and 8% active pilot, with a 2-point increment for SAVE-labeled records. Follow-up probabilities are separately seeded (14% E-Verify, 24% SAVE). Elapsed duration is simulated lognormal plus an issue-related increment, capped by time available at a single snapshot. No real service levels, verification outcomes, or population characteristics are used.

## Results
1,019 of 7,200 observations flagged (14.15%; illustrative Wilson interval 13.37–14.98%). There are 50 open records; median closed duration 0.55 and nearest-rank P90 1.88 simulated workdays. Follow-up review rate 18.86%. Difference-in-differences from unrounded counts: overall −10.06 percentage points, E-Verify label −9.44, SAVE label −10.67. Excluding final one/two weeks: −9.58/−10.20 points. These differences are expected in direction because the intervention was seeded by construction; random variation also contributes. Version 2.0's exact count-based contrast was −7.00 points; do not compare versions as real temporal improvements.

## Reconciliation
Separate ingest fixture: 7,220 rows, 7,190 accepted, 30 quarantined (12 duplicate rows, 8 unknown IDs, 10 missing flags). First occurrence retained; missing flags are quarantined, not recoded. The analytical dataset is clean by construction and is not the contaminated ingest fixture. 7,190 accepted IDs plus 10 missing flags reconcile to the 7,200 expected unique IDs. Weekly strata reconcile exactly to clean population count and issue count. See exception log and reproducible assertions.

## Definitions and limitations
Issue rate = flagged / all cohort rows. Follow-up rate = follow-up indicator / all rows. Open count = not closed at snapshot. Median and P90 exclude open cases, so they can underestimate eventual durations; sensitivity excludes recent cohorts rather than solving censoring. Wilson intervals assume independent Bernoulli observations; they illustrate precision, not inference about federal operations. DiD = 100×[(B post − B pre) − (A post − A pre)] on proportions, not rounded percentages. Two fictional teams do not identify a real causal effect or support cluster inference; no parallel-trends assumption is validated. For real work, obtain approval, validated data lineage, credible independent units, preregistered metrics, privacy reviews and a suitable design.

## Testing
30 requirements, two fixtures each; independent fresh-state tests run for seeded candidate and corrected build. Eight candidate failures concern duplicate handling, review gate, stale version, timeout recovery, modeled focus targets, aggregate counts, export authorization and audit retention. Corrected model passes all 60; no actual browser accessibility or security testing is inferred. All role restrictions in the demo are illustrative, not production access controls.
