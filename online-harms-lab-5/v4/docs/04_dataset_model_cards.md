# Dataset and model cards

**Independent AI-assisted fictional research communications work sample. All benchmark records, ratings, contexts, timelines and organizational scenarios are synthetic. No real posts, protected-group examples, deployed language models, platform data, AddressHate affiliation or measured harm reduction.**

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
