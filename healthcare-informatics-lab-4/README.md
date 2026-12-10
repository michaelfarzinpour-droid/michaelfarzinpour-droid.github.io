# Healthcare Informatics, Enterprise Business Intelligence & Clinical Operations Analytics Lab 4.0
Independent AI-assisted educational portfolio work, 2026. All records, clinics, outcomes and operational decisions are fictional; no Kaiser Permanente affiliation, patient data, clinical employment or live system access.

Open `index.html` in a browser. The 20 modules run offline from embedded aggregates. `briefing.html` is a 25-slide HTML executive readout. The complete local Version 4.0 archive includes `docs/implementation.xlsx`, `data/warehouse.sqlite`, CSV inputs, SQL and model outputs. Those companion files have not yet been uploaded to this website.

## Rebuild
Python 3.10+; `pip install -r requirements.txt`, then `python build.py`, then `python render_dashboard.py`. Rebuild replaces the local synthetic database. Random seed 41026; outputs may differ slightly across dependency versions. `sql/analysis.sql` and `sql/queries.json` contain 35 executed queries; `outputs/query_*.csv` contain results. `outputs/validation.json` has 59 passing checks. Source corrections, replay, stale revisions and a failed transaction are tested locally. The pipeline is a deterministic batch simulation, not a scheduled production service.

## Version changes
V4 is a new deterministic fictional cohort, not an extension of V3's individual records. It increases the 26-week design to 52 weeks, preserves the same conceptual measures while changing the no-show denominator to all scheduled appointments, adds capacity/referral tables, versioned correction handling, comparative prediction, a randomized simulated pilot, governance and delivery artifacts. Do not compare V3 and V4 metrics as a longitudinal change.

## Limits
Power BI Desktop and DAX/M execution were not available; `bi/` is an import and measure specification, not a native PBIX/PBIP. No EHR integration, live scheduler, real privacy enforcement, security certification or deployment. The model uses generated pre-visit fields (including a simulated prior-missed count, not calculated from longitudinal claims). Retrospective corrected inputs are not a true point-in-time feature store. Pilot effects are deliberately seeded; all outcomes are illustrative. Independent execution and review by the portfolio owner is still required.

## Online edition
[Interactive lab](index.html) · [Executive briefing](briefing.html). Rebuild instructions below describe the full offline archive, not this web-only edition.
