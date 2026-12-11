# Online Harms, Narrative Detection & AI Safety Research Communications Lab 5.0

Independent AI-assisted portfolio | Synthetic feature experiment + historical published aggregate analysis | No AddressHate affiliation, actual platform data, live model testing or measured harm reduction.

Open `index.html` offline or host the entire directory as a static website. It has 18 module links (some point to the intact V4 archive), interactive V5 stress tables, historical benchmark analysis, 10 new decisions and a publication library. V4 supplies 12 original decision scenarios and 10 original Markdown samples; V5 adds seven Markdown documents, five polished PDFs, a native Excel workbook and 15-slide PowerPoint. V4 remains explicitly labeled as a historical internal experiment.

## Reproduce
`pip install -r requirements.txt`; `python analyze_v5.py`; `python build_v5.py`. The original frozen V4 dataset is used as input. To regenerate V4 separately, see `v4/README.md`. New models use validation-only threshold selection. The 16 new checks ran successfully. No candidate independent verification.

## Published aggregate source
Röttger et al. (2021), HateCheck, Table 2, p. 46. https://aclanthology.org/2021.acl-long.4/ Raw benchmark retrieval failed (DNS), so only Table 2 aggregate values are transcribed; no case-level data, predictions or hateful text are included. Balanced accuracy and label gaps are calculated from rounded values. No license claim or case-level evaluation.

## Limitations
No actual platform data, deployed AI, real annotators, legal approval, independent evaluation, harm reduction or AddressHate affiliation. Synthetic perturbations are illustrative, not estimates of operational shift. The source publication is historical. Linear and Airtable were not used; Excel/CSV are mock equivalents. Review before using this as a personal work sample.

## QA status
See `outputs/qa_status.json`. Chromium tests loaded the HTML via `set_content` because direct file navigation was blocked by the browser environment. Tested controls, decision reveal, mobile width, and local target existence; live hosting and actual navigation to linked files were not tested. PDF pages were rendered and reviewed; the Excel workbook was reopened and formula structure checked, not recalculated in Excel. PowerPoint was reopened and slide count checked; slide rendering was not independently verified. No full accessibility certification.
