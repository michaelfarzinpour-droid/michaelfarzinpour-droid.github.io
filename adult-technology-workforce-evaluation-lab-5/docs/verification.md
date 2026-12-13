# Version 5.0 verification
- Original 15 V4 automated data checks retained (baseline file). V5 `upgrade.py` executed: 74/74 new checks passed, including site and wave reconciliation, model convergence, seeded defect recovery and transitions. See `data/validation_v5.csv`.
- `qualitative_v5.py` executed: 480 unique authored scenarios, 96 label fixtures, 78 agreements as engineered; assertions passed. Not actual coding reliability.
- `verify_sql.py`: 35/35 SQLite queries executed against clean and staging tables. See `data/sql_verification.csv`.
- Workbook: six sheets generated, capacity formulas inspected; data analyst −30.4 hours and qualitative researcher −26 hours as designed.
- Native R, Salesforce and Tableau not executed. R companion covers baseline only. SOQL is illustrative; Tableau extracts and build specifications are not native workbook verification.
- Targeted evidence review is based on linked public source summaries, not a systematic review. Quasi-experimental fixture uses a separate seeded outcome, not an implemented program.
- Chromium browser test: 20 navigation modules, 40 decision prompts, all 120 response buttons, dashboard filter and reset, 40 briefing slides verified with no page JavaScript errors. Local-file navigation was blocked by environment policy; browser test embedded the exact local JS data in HTML, rather than testing local-file loading. GitHub Pages deployment and relative-resource fetching were not tested.
