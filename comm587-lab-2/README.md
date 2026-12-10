# Applied Quantitative Methods, Communication Data Science & Capstone Instruction Lab 2.0

> **Public web preview:** The interactive site and selected teaching resources are published here. The complete 89-file release, notebooks, datasets, lecture deck, and executable capstone remain in the separate local ZIP and are not all hosted in this directory. The following README describes that full release. External Spark/Tableau execution remains unverified.

Michael Farzinpour, PhD | Independent AI-assisted instructional prototype | December 2026

This is a proposed work sample for USC COMM 587, not an approved USC syllabus, a course previously taught, or evidence of professional Spark deployment. Review and independently verify the materials before presenting them as your own teaching demonstration.

## Explore
Open `index.html` after extracting the entire ZIP. It provides 14 expandable teaching modules, answer notes, an age-band filter and downloadable resources. Keep the folders together. No server is required for the static dashboard.

## Reproduce locally
Python 3.11 recommended. From repository root:

```sh
python -m venv .venv
# activate the environment for your operating system
python -m pip install -r requirements.txt
python src/prepare_data.py
python src/analysis.py
python src/acs_case.py
python -m unittest discover -s tests -v
```

The historical data are an unweighted 944-row subset of ANES 1996 distributed by statsmodels (public-domain designation in package metadata); the synthetic randomized message test contains 2,400 generated rows. They must not be merged or described as current population estimates or real experiment outcomes. See `data/README.md` and `teaching/capstone_memo.md`.

## Spark extension (not executed)
Install Java 17+ and set JAVA_HOME as appropriate; use a compatible Python version and `pip install -r requirements-spark.txt`. Run `python src/spark_lab.py` or the Spark notebook. Expected counts: control 292 successes / 1,200, plain language 359 / 1,200. The local runtime is an instructional example, not an enterprise cluster or performance benchmark. The authoring environment could not install PySpark; runtime execution remains unverified. See https://spark.apache.org/docs/latest/api/python/getting_started/install.html .

## Tableau extension (native-format draft, not runtime validated)
Follow `tableau/README.md` and `teaching/tableau_guide.md` using the respondent and interval CSV files in `outputs/`. The browser dashboard is a reference, not a Tableau workbook. A hand-authored experimental TWB is included, but may require rebuilding. Native Tableau execution/rendering remains unverified.

## GitHub
Initialize or upload this directory to a repository (only with permission). The `.github/workflows/check.yml` workflow is supplied for reproducibility; no remote workflow has been executed or repository published as part of Version 2.0. Use a descriptive commit, verify CI and review data terms before public sharing.

## Verification
Python reference script executed; SQL aggregation matched pandas; local tests are recorded in verification/verification.md. Source data, assumptions, generated results, and model limitations are documented. Spark and native Tableau are unverified; instructor should personally execute and evaluate those components before claiming hands-on proficiency. AI assisted in drafting, coding, design and documentation. No official USC endorsement implied.


## Version 2.0 additions
- 70-slide teaching deck and instructor notes; 14 weekly problem sets with 42 worked answers.
- 17 published aggregate ACS estimates, source documentation, second notebook and accessible browser explorer.
- Standalone sample capstone folder, executive memo and QA guide.
- Second scripted teaching demo, draft native-format Tableau TWB, separate Spark CI job, expanded verification.
- No publication to GitHub or actual remote CI execution; no validated Tableau or PySpark runtime.

The two new notebooks (`03_acs_access_case.ipynb`, `04_methods_workshop.ipynb`) have executed outputs. `verification/verification.md` records the tested scope and remaining external tool requirements. The standalone capstone is fictional and has its own five local tests.