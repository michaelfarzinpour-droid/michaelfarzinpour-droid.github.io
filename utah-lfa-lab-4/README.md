# Utah Legislative Performance Measurement, Government Process Improvement & Fiscal Analysis Lab 4.0
Michael Farzinpour | Independent AI-assisted portfolio | December 2026

Open `index.html` for the advanced workspace; link to the preserved Version 3.0 dashboard for the original 16 modules. Version 4.0 adds eight modules with two decisions each (24 modules, 32 decisions across both workspaces). Synthetic records remain unchanged: 9,600 cases across four fictional sites. Historical public Utah documents are separate, not used to estimate fictional intervention results.

## Reproduce
1. `python baseline-v3/analysis/analyze.py` reproduces original case data (standard library).
2. `python analysis/advanced.py` regenerates value-stream, Pareto, p-chart, descriptive pretrend/placebo/sensitivity, FMEA and five-year fiscal tables, with seven extension checks. 12 original checks retained.
3. `python build_dashboard.py` recreates the advanced browser workbench.
4. `python build_advanced_workbook.py` builds the supplemental formula-driven workbook (artifact_tool).
5. `python build_slides.py` creates briefing and training slides (python-pptx).

## Evidence boundaries
Real historical documentary cases: UPDES permit evaluation, HB 532 S02 fiscal note and bill text, FY27 governor budget recommendations. See `data/public_evidence.csv` and public report. These are historical examples, not current legal advice or claims about the enrolled law. The UPDES source has an ambiguous FY26 baseline label; retain it as printed, confirm before reliance. All operations, costs, targets, fund allocation, FMEA ratings and proposed changes are fictional. Four nonrandom sites; no causal inference, no formal parallel-trends test, no cluster inference. P-chart is an illustrative binomial chart; investigate dependence/overdispersion before operational adoption. Fiscal model assumes constant real dollars, full-year adoption, no local or revenue estimates, no actual appropriation. Capacity is not cash. No Lean/Six Sigma/RBA certification or Utah employment implied.

## Deliverables
Two complementary workbooks (original nine sheets plus advanced workbook); updated briefing; workshop slides and facilitator guide; public brief, mock testimony, risk and implementation toolkit; source register and reproducible data. Personal review and independent execution before claiming skills. Partial online edition published to GitHub; see availability notice.

Online edition: the interactive dashboards, analysis scripts, selected data summaries and documentation are available. Some downloadable files in the complete offline package (including Excel, PowerPoint and raw synthetic CSV) are not yet hosted. The baseline Python script regenerates the synthetic dataset.
