# Sample student capstone: reaching audiences responsibly

**Fictional student exemplar, AI-assisted**, not real coursework or USC submission. Decision: how should a communication team evaluate channel access and message format without overstating causal evidence? Three separate datasets: historical ANES, 2021 ACS published aggregates, and a generated experiment.

## Reproduce
Run `pip install -r requirements.txt`, `python src/prepare_data.py`, `python src/analysis.py`, `python src/acs_case.py`, and `python -m unittest discover -s tests -v` from this directory. Optional Spark: install Java 17+ and requirements-spark.txt, then run `python src/spark_lab.py`. Do not claim execution until logged.

## Outputs
Source provenance in data/README.md; derived tables and summary JSON in outputs/; decision brief in executive_brief.md. Publish only after verifying terms and reviewing code. Initialize Git locally, commit, then create remote only if authorized.
