# Grocery Ecommerce, CPG Brand Insights & Retail Media Intelligence Lab 3.0
Independent AI-assisted portfolio simulation by Michael Farzinpour. No Instacart affiliation, commissioned client work or actual advertising outcomes.
## Run
Open index.html in a modern browser. The public repository includes the aggregate extracts and reproducibility script, rather than distributing the full synthetic line-level dataset or upstream source matrix. No external dependencies for dashboard. To reproduce: python build.py (numpy, pandas, openpyxl, python-pptx); the script fetches the original public input files when missing and recreates the complete synthetic transaction file and associated analysis.
## Scope
15 dashboard modules; 160,000 synthetic grocery lines over 52 weeks, 6 fictional advertised CPG accounts, 3,744 media cells, separate 6,000-person synthetic experiment. Seeded Harvest Lane beverage decline is fictional. Observed public arules basket data is kept distinct; see public_sources.md.
## Limitations
Half-year comparisons, not YoY. No observed customer ID in public data, no real media/transaction linkage, no observed revenue incrementality. Availability is unweighted. Margin and saturation are sensitivity assumptions, not optimization. Six Excel sheets and Tableau-ready common-grain CSV; native Tableau workbook not supplied or validated. No claims of real sales growth. Full native interactive browser visual rendering not verified.
## QA results
Verified 160,000 transaction lines, 3,744 media cells, consistent customer identity per basket, click/conversion bounds, category share sums, one-to-one Tableau extract join, all six SQLite queries, observed matrix dimensions and nonnegative binary presence, JavaScript syntax and all 15 view-generation paths with a DOM stub. Browser binary unavailable for visual verification.
