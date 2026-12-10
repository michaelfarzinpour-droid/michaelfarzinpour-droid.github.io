# Utah Legislative Performance Measurement, Government Process Improvement & Fiscal Analysis Lab 3.0
**Michael Farzinpour | Independent AI-assisted portfolio | December 2026**

Open `index.html` locally or deploy the folder to a static site. No external JavaScript dependencies. Use Performance dashboard, Fiscal model, Decision lab (16 scenarios), and Evidence & QA. The model uses an invented application-processing program, four fictional sites and synthetic case records. No Utah employment, actual agency performance, official fiscal note or policy advice is implied. Real institutional context is documented separately in `data/source_register.csv` (reviewed 2026-12-10; verify current statutory effective text before reliance).

## Reproducibility
From repository root: `python analysis/analyze.py` (Python standard library). It regenerates the 9,600-row CSV, JSON metrics and QA output from fixed seed 3382. `python build_content.py` rebuilds the browser dashboard and briefing from results. `python build_workbook.py` builds the Excel workbook (requires artifact_tool). See dictionary.csv. Generated results are fictional. Pilot begins week 13 in North/Central; East/South comparison. All cases are modeled as observed through decision; no censoring is modeled. Means, medians, nearest-rank P90, binary rates and survey respondent rates. Timely accurate resolution uses ≤15 days AND accurate; denominator all received cases. No protected characteristics collected. The synthetic intervention is deliberately seeded; difference-in-differences is descriptive (post−pre pilot minus post−pre comparison), not causal; no cluster inference with four sites. Survey satisfaction is among responders only; no weighting or imputation. No claims of Lean/Six Sigma or RBA credentials. Fiscal assumptions are fictional, annualized, undiscounted; cash realization is user-selected and must be validated, not automatically equated to released capacity. No local or revenue effects estimated. 

## Files
- index.html: standalone browser dashboard, decisions and adjustable fiscal model
- data/: synthetic CSV, data dictionary, results, QA and source register
- analysis/: reproducible generator and execution log
- deliverables/: formula-driven workbook and legislative briefing
- build_content.py, build_workbook.py: generation scripts

## Human review checklist
Review source effective dates; rerun scripts; inspect workbook formulas and compare browser outputs; validate any resume claim against personal participation. No actual agency implementation or results. No publication until explicitly authorized.

Online edition: the interactive dashboards, analysis scripts, selected data summaries and documentation are available. Some downloadable files in the complete offline package (including Excel, PowerPoint and raw synthetic CSV) are not yet hosted. The baseline Python script regenerates the synthetic dataset.
