# Stress test protocol and results

Independent AI-assisted portfolio | Synthetic feature experiment + historical published aggregate analysis | No AddressHate affiliation, actual platform data, live model testing or measured harm reduction.

## Design
Reuse the original 2,400 synthetic records and family-separated partitions. Fit three supervised comparators on labeled training records; choose a threshold on validation only by maximizing F1 with false-positive rate <=10%. Fixed surface comparator retains 0.60. No test-driven retraining.

## Stress conditions
Original; reduced separation (55% original features, 45% training means, independent Gaussian noise SD 0.18, clipped); random 30% feature masking with training-mean imputation; combined perturbation. Seed 505. Same 443 labeled test IDs in each condition. The 37 ambiguous cases remain unscored.

## Results
Context logistic F1 94.6% to 69.0%; recall 90.8% to 57.8%. Combined-stress random forest F1 74.5%, FPR 19.8%. These are conditional synthetic outcomes, not population estimates.

## Decision
Compare every category and abstention workflow; do not select a deployment model from these synthetic results. A validation FPR cap is not a guarantee under distribution shift. Publish counts, thresholds and scripts; seek independent review.
