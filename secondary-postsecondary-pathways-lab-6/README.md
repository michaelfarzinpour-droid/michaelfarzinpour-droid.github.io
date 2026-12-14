# Secondary & Postsecondary Pathways, Education Policy & Advanced Causal Inference Research Lab 6.0

**Publication status: interactive preview only.** The two HTML pages are published; the remaining source, data and documentation files described below are not yet transferred. Reproduction instructions apply to the complete local ZIP package, not this partial online folder.

Independent AI-assisted portfolio prepared for Michael Farzinpour, PhD. No affiliation with AIR, commissioned evaluation, real student data or observed causal effects.

Open `index.html` (12 new sections) and `version5.html` (12 archived foundational sections). Dashboard controls use precomputed results, not live statistical execution. Historical ECS 51-jurisdiction policy codes are separate from all synthetic data. Federal raw file retrieval was blocked; published federal aggregates are retained in the Version 5 archive. R is not installed; R scripts were not executed. Named modern DiD packages and robust bias-corrected RD were not run.

## Reproduce
From repository root, `pip install -r requirements.txt`, then `python analysis/run.py` (V5), `python analysis/build_site.py` (writes original index; copy it to version5.html), `python analysis/upgrade.py`, `python analysis/build_v6.py` (restores V6 index). Use `OPENBLAS_NUM_THREADS=1` for predictable resource use. Seeds 5142026 and 62026. Run optional `Rscript analysis/replicate_v6.R` for point estimates only if R installed. V6 uses 36,000 cohort students and 144,000 follow-up rows, 7,200 cluster RCT records, 9,000 observational records, the retained 8,000 RD records, and an independent 72-month CITS series. 138 new validation checks passed. See `docs/v6_methods.md` and `docs/v6_protocol.md` for identification, source links, limits and review checklist.

## Repository
- `analysis/`: executed Python generation, estimators, checks and static-site builders; optional unexecuted R scripts.
- `data/`: synthetic files and historical ECS policy coding; V5 data preserved.
- `results/`: executed model results and validation logs.
- `docs/`: technical manuscript, proposed analysis plan, research operations and data management, policy sources and archived V5 documents.

Review and independently reproduce the code before representing personal proficiency. No claim of actual program effectiveness, human interviews, official WWC review, or funding award.