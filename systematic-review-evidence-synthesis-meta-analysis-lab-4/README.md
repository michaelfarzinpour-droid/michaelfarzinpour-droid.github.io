# Systematic Review, Evidence Synthesis & Meta-Analysis Lab 4.0
Prepared for Michael Farzinpour | December 15, 2026 Pacific | Independent AI-assisted portfolio work sample

[Open the interactive lab](https://michaelfarzinpour-droid.github.io/systematic-review-evidence-synthesis-meta-analysis-lab-4/) · [Technical report](docs/VERSION_4_RESEARCH_REPORT.md) · [Decision brief (PDF)](docs/DECISION_BRIEF_V4.pdf)

Start with index.html; standalone static dashboard. **Version 4:** bounded primary-report review and adjusted arithmetic synthesis, linked extraction register, family deduplication, variance reconstruction, sensitivity and methodological appraisal. No new formal or exhaustive systematic review, WWC rating, AIR affiliation or independent human dual review.

## New evidence track
All 27 WWC 2021 Recommendation 6 rows screened: 19 non-grade-one, three grade-one design/intervention/comparator exclusions, two pending primary reports and three accessible quantitative families. Adjusted effects from three primary reports with approximate standardized sampling variance. One explicitly overlapping reanalysis identified and retained only as alternate raw substitution. Twelve synthesis specifications and 24 additional executable checks (117 cumulative). Study-level independence, full source extraction, and two pending reports need human verification.
- docs/VERSION_4_RESEARCH_REPORT.md, docs/DECISION_BRIEF_V4.pdf
- data/v4_primary_screening.csv, v4_retrieval_log.csv, v4_study_family_register.csv, v4_adjusted_extraction.csv, v4_raw_extraction.csv, v4_methodological_appraisal.csv, v4_independent_checklist.csv
- outputs/v4: effect calculations, meta_sensitivity.csv, forest and sensitivity plots, validation register, results JSON.

## Preserved separate tracks
WWC 2021 guide Table C.14 (27 rows, 56 domain entries, nine domains reconciled; unresolved max N difference), 56 historical school-calendar effect estimates, 48 historical writing-to-learn effect estimates, separate bounded V2 search map (six unresolved candidates), 300 fictional records for simulated review. No pooling between tracks.

## Reproduce
Install Python dependencies, then run from this lab directory:
```sh
python -m pip install -r analysis/requirements.txt
python analysis/generate_mock.py
python analysis/build_packets.py
python analysis/analyze.py
python analysis/advanced_models.py
python analysis/build_wwc_map.py
python analysis/build_report.py
python analysis/build_v2_report.py
python analysis/build_v3.py
python analysis/build_v4.py
python analysis/build_dashboard.py
node analysis/test_dashboard.js
python analysis/build_v4_brief_pdf.py
```
R scripts through V4 supplied for future verification; no R executable found here. Node mock-DOM logic tests passed; full browser visual and download verification remains pending. The captured source inputs are transcriptions, not automatically re-fetched articles. The original build was local; this Version 4.0 directory is the GitHub portfolio release. Verify SHA256 manifest and independently recheck source records before presenting personal execution.
