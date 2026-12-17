# Internet Governance, Domain Name Policy & Multistakeholder Implementation Analytics Lab 2.0

Independent AI-assisted portfolio work sample prepared for Michael Farzinpour, PhD. Not affiliated with ICANN. All simulated results, workplans, staffing, costs, comments, risk values, readiness flags, tests and exercise answers are fictional.

## Open
Extract the ZIP and open index.html in a modern browser, or use the self-contained HTML. No server, network or API key required for analytics. Official source links require an Internet connection. The PowerPoint in deliverables/ is available in the extracted ZIP. Export buttons create local files. No network submission occurs.

## Contents
18 modules; 240 synthetic work items; 600 fictional comments; 36 official source records; 16 source-linked recommendation rows (all 14 Phase 2 recommendations + two selected Phase 1 fee recommendations); 27 scenarios; 35 decision exercises. Includes executive PowerPoint briefing, charter, escalation SOP, community update, AI review protocol, data dictionary, source code, CSVs and work products.

## Reproduce
Python 3.10+: python analysis/build_data.py, then python analysis/embed_data.py. Node >=18: node analysis/test_logic.js. R: Rscript analysis/validate.R from root; independently reconstructs critical path, scenario costs, and illustrative coding agreement. The independent R script passed using WebR (R 4.6.0); see data/r_replication_summary.csv and analysis/r_replication_output.txt. Compare the output using python analysis/compare_replications.py. Alternatively, install WebR in the project root (npm install --no-save webr@0.6.1) and run node analysis/run_r_webr.mjs; this uses the same base-R script. No dependencies needed for core Python and Node logic scripts. Browser regression: install Python Playwright and run `playwright install chromium`, then `python analysis/test_lab.py`. Set CHROMIUM_EXECUTABLE to use an installed Chromium binary.

## Interpretation
The official source register records documented policy actions, not completion of policy implementation. The DAG propagates predecessor delays but has no resource leveling, and capacity/cost assumptions are illustrative. Scripted coding labels do not establish human reliability or actual community sentiment. No measured policy effectiveness, operational access, actual cost or technical certification. No public repository created.
