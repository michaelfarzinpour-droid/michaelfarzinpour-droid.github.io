# Research brief | When context changes a detection decision

**Independent AI-assisted fictional research communications work sample. All benchmark records, ratings, contexts, timelines and organizational scenarios are synthetic. No real posts, protected-group examples, deployed language models, platform data, AddressHate affiliation or measured harm reduction.**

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
