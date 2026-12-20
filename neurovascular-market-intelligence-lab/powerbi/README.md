# Power BI Desktop project source

Open `Neurovascular.pbip` in a current Windows Power BI Desktop release with Power BI Project enhanced report developer features enabled if required. Keep the adjacent Report and SemanticModel folders together. The six import tables are self-contained M partitions generated from the data CSVs; no absolute file paths or paid API keys are necessary. This is programmatically authored PBIP/PBIR/TMSL model.bim source, not a compiled PBIX or deployed dashboard.

## Report pages
1. Market sizing (select scenario/year/region; annual TAM, SAM, procedure and market spend measures)
2. Volume forecast (all annual scenarios; region filters; CAGR and annual unit/price cards)
3. Account segmentation (fictional accounts; filters by region, segment and tier)
4. Reimbursement (three fictional cases and cost/payment comparisons; select exactly one case for cards)
5. Competitive evidence (product positioning and source register; no rankings)

## Method and acceptance checks
- Select Base, 2031, all regions on Market page. Annual procedures ≈ 51,948; annual realized market ≈ $395.2M; company proxy ≈ $86.95M. Test Conservative and Expansion separately — never add scenarios. Measure defaults to Base/2031 if selection absent or multiple; explicitly check the selection label. Geography is illustrative.
- In Forecast, leave Scenario unfiltered for three lines. Select one region and compare the Python-generated CSV; year context in line chart provides annual value. Cards default to Base/2031 when not uniquely selected.
- Account count should be 72 without filtering. Test each center type. Records are fictional, not lead lists.
- Payment and balance cards are blank unless one case is selected. Compare CSV formula. Payment rates and costs are synthetic and incomplete.
- Competitive filter should change six public product entries; review source links in CSV and verify specific labeling separately.
- Refresh and compare data row counts, then inspect every visual. Save a PBIX copy only after Desktop verification. If an authored visual needs repair, follow Dashboard_Spec.md to create it from the embedded model or import the provided CSVs into a blank report. DAX expressions appear in Measures.dax.
- Native project source is generated and 46 native report/project JSON files passed their published JSON schemas, and visual references were checked against semantic-model fields. Repeat using the included validator. This machine does not have Windows Power BI Desktop. Desktop opening, DAX execution, refresh and visual rendering have not been verified. Browser dashboard is a separately functional preview, not a Power BI screenshot.

## Schema and version
Format follows Microsoft PBIP/PBIR and model.bim documentation (MS01, MS02 in data/sources.csv). Generated model contains six tables, measures with explicit filter semantics, and a source-to-competitor relation. Update CSV inputs and rerun analysis/build_powerbi.py to regenerate. No SharePoint deployment included.
