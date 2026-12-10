# Version 2.0 verification record

**Executed locally:** Python data preparation and historical/synthetic analysis; SQL reconciliation; ACS aggregate case; ACS and diagnostics notebooks; 10 main unit tests; standalone capstone pipeline and 5 unit tests. The 70-slide deck rendered in LibreOffice, with representative slide layouts visually inspected. The ACS source values were checked against the Census report table image. HTML filter logic tested in Chromium using the document content (direct file navigation restricted); relative resource links checked for existence.

**Not executed:** PySpark (dependency unavailable in authoring environment; Java exists); Tableau Desktop/Public (native-format draft XML parseable only; may require repair or rebuild); GitHub remote publication and CI; live or recorded teaching. No student outcomes or enterprise deployment are claimed. The instructor should independently run each exercise and verify all materials prior to demonstrating them.

See `analysis_log.txt`, `acs_log.txt`, `test_log.txt` and `sample_test_log.txt`. The 10 main tests include local schema, data, reconciliation outputs, and draft XML structure checks; they do not certify external tools.
