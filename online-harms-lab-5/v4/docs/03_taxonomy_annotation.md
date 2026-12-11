# Taxonomy and annotation protocol

**Independent AI-assisted fictional research communications work sample. All benchmark records, ratings, contexts, timelines and organizational scenarios are synthetic. No real posts, protected-group examples, deployed language models, platform data, AddressHate affiliation or measured harm reduction.**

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
