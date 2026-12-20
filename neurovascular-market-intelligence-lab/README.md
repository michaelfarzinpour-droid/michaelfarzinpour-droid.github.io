# Neurovascular Market Intelligence & Competitive Strategy Lab 1.0
**Michael Farzinpour, PhD, MA, MCM — Independent portfolio work sample · December 2026**

A U.S. acute ischemic stroke (AIS) mechanical-thrombectomy market-intelligence simulation, tailored to the responsibilities of a Lead Analyst, Market Insights in a neurovascular business. This is independently AI-assisted; not a Stryker project, commissioned research, clinical guidance, or a claim of actual market size, market share, product superiority, coverage, actual contracts or reimbursement. No real patients or hospital accounts are represented.

## December 20, 2026 — public-evidence volume benchmark
Start with the [public-evidence decision brief](docs/Public_Evidence_Brief.md) for market sizing and forecast scenarios anchored to published U.S. thrombectomy estimates. [Reproducible Python model](analysis/public_volume_model.py), [historical estimates](data/public_volume_history.csv), and [scenario outputs](data/public_volume_scenarios.csv) are available. The original interactive dashboard below remains a separate synthetic training simulation; its market and revenue figures should not be substituted for the evidence-based benchmark. The update identifies CMS reimbursement data sources, but does not extract CMS claims or validate manufacturer revenue.

## Run
Unzip the folder, then open `index.html` in a modern browser. No server or network access is required for the dashboard itself; public evidence links require internet. Explore ten modules: Executive Overview, Market Sizing, Volume Forecast, Competitive Intelligence, Customer Segmentation, Reimbursement, Research & Brand Insights, Intelligence Repository, Strategic Planning and Power BI Dashboards.

To serve as a local or GitHub Pages website:
```sh
python -m http.server 8000
```
Open http://localhost:8000. For GitHub Pages publish the contents of this directory as the web root (index.html, style.css, app.js, data.js and related folders). Portfolio entry point: https://michaelfarzinpour-droid.github.io/neurovascular-market-intelligence-lab/.

## Deliverables
- Interactive browser decision workbench; scenario / year / regional controls and assumption sliders.
- 72 forecast rows (3 alternative scenarios × 6 years × 4 allocated regions) and 72 entirely fictional center accounts.
- Six product entries and 13 cited public sources. Products are not rated or ranked.
- Three fictional hospital payment/cost cases and a bounded operating payment simulator.
- Data dictionary, research plan, RFP scorecard, repository template, executive brief, methodology and tests.
- Power BI native project source (PBIP/PBIR + model.bim), embedded tables, DAX measures, visualization specifications and input CSVs. Power BI Desktop Windows is required to verify refresh/visuals.

## Reproduce
Python 3.10+ standard library only:
```sh
python analysis/model.py
python -m unittest discover -s tests -v
python analysis/build_powerbi.py
```
The last command rebuilds source files, not a compiled PBIX. Browser uses the generated data.js. Node tests/check_javascript.mjs checks numeric parity and view generation; the optional browser_smoke.py requires working Chromium. See docs/Validation.md for executed and unexecuted checks. See `docs/Methodology.md` for definitions and `powerbi/README.md` for Desktop review.

## Portfolio disclosure
Public anchors and product positioning are sourced; eligibility, access, uptake, price, share, regional allocations, fictional accounts and payment values are hypothetical. Any conclusions concern modeled outcomes, not observed behavior. Clinical, regulatory, legal, coding, and commercial review would be necessary before operational use. No Stryker trademarks or logos appear in the interface.
