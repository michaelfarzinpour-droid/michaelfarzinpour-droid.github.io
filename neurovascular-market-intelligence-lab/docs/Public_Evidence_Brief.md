# U.S. thrombectomy market sizing: public-evidence benchmark
December 20, 2026 | Independent AI-assisted portfolio analysis, not Stryker work

**Planning decision:** Use published utilization estimates as the starting point for volume planning; refresh the baseline with recent reconciled claims before allocating resources. Do not present device sales, market shares, or reimbursement as observed when no verified commercial inputs have been obtained.

## Historical evidence and forecast assumptions
The published U.S. annual mechanical thrombectomy procedure estimates in Rai et al. (Figure 2) yield approximately 24.2% annualized growth over 2015–2021, but only 6.6% over 2019–2021. An independent 2025 conference abstract by Namphol et al., using weighted National Inpatient Sample discharges identified by ICD-10 codes, estimates 43,015 thrombectomy hospitalizations in 2022. This later estimate provides a benchmark, not a directly comparable continuation of the earlier series. Neither dataset is a current census of procedures or sales.

| Year | Published estimate | Source / unit |
|---|---:|---|
| 2015 | 10,693 | Rai et al., estimated procedures |
| 2019 | 34,451 | Rai et al., estimated procedures |
| 2021 | 39,164 | Rai et al., estimated procedures |
| 2022 | 43,015 | Namphol et al., weighted MT hospitalizations |

## Evidence-anchored scenario model
Starting with the 2022 estimate, project the same hospitalization proxy as 43,015 × (1 + assumed annual growth)^(year − 2022). Rates of 3%, 7%, and 10% are analyst-selected scenarios; the middle rate rounds the earlier 2019–2021 CAGR. They are neither estimated prediction intervals nor validated forecasts. All years after 2022 are projections; even 2026 is not an observed estimate.

| Assumption | 2026 scenario | 2031 scenario |
|---|---:|---:|
| Slow: 3% | 48,414 | 56,125 |
| Base: 7% | 56,384 | 79,081 |
| Expansion: 10% | 62,978 | 101,427 |

The 2031 range supports evaluating capacity and customer research before committing to a single market-volume target. The publicly reported 2022 counts for South Atlantic (9,770), Pacific (6,175), and East North Central (6,035) together comprise approximately 51.1% of the reported national estimate. This concentration motivates regional research, not a claim about addressable accounts or market share.

## Competitive positioning and research implication
Scope: comparison of public manufacturer messaging for three acute ischemic stroke thrombectomy offerings; reviewed December 20, 2026. This is an AI-assisted secondary research comparison, not a head-to-head trial, clinical recommendation or verified market-share analysis.

| Offering | Manufacturer-described positioning | Source |
|---|---|---|
| Stryker Trevo NXT ProVue Retriever | Stent retriever optimized for combined use with aspiration catheters. | [Stryker Trevo NXT](https://www.stryker.com/us/en/neurovascular/products/trevo-nxt.html) |
| Medtronic Solitaire X Revascularization Device | Stent retriever positioned for clot retrieval; Medtronic also lists a kit with Solitaire X, a React catheter and a Phenom microcatheter. | [Solitaire X device](https://www.medtronic.com/en-us/healthcare-professionals/products/neurological/neurovascular/stent-retrievers/solitaire-x-revascularization-device.html); [XPACK330](https://www.medtronic.com/en-us/products/product.XPACK330.html) |
| Penumbra RED reperfusion catheter family | Aspiration catheters within the integrated Penumbra System, which also includes the 3D Revascularization Device and ENGINE aspiration source. | [Penumbra neuro thrombectomy system](https://www.penumbrainc.com/products/neuro-thrombectomy/); [Penumbra ENGINE](https://www.penumbrainc.com/products/penumbra-engine/) |

**Finding and implication:** The three public pages emphasize different aspects of overlapping workflows: Stryker foregrounds combined retrieval and aspiration, Medtronic foregrounds clot retrieval, and Penumbra presents RED within an integrated system. These are differences in messaging, not exclusive treatment capabilities; the accessory offerings demonstrate overlap. Accordingly, research should test workflow compatibility and purchasing criteria rather than infer product preference, comparative safety or efficacy, actual utilization, or market share. No customer interviews or procurement results were collected for this comparison.

## Reimbursement and market access
CMS Medicare Inpatient Hospitals by Provider and Service and Geography and Service datasets provide information on Original Medicare fee-for-service inpatient discharges, charges and payments by MS-DRG. These are appropriate next-step sources for hospital-level reimbursement research. Validate the fiscal-year code definitions with coding specialists; an MS-DRG may cover multiple procedures and is not an MT-specific device count. Use discharge-weighted averages and document coverage and suppression; never add provider- and geography-level totals. Medicare payments are hospital episode economics, not manufacturer device revenue. No CMS claims rows or dollar estimates were extracted in this update. A defensible device revenue model needs independently verified units per procedure and net selling price, and remains out of scope for the evidence-based forecast.

## Reproducibility and limitations
Run `python analysis/public_volume_model.py data` from the lab root. The script transcribes the published aggregates, computes CAGR, exports historical and projected CSVs, and tests the scenario ordering and common baseline. The 2022 source is a conference abstract rather than a full validation study; years differ across studies and coding definitions may differ. Neither current procedure volumes nor actual revenue were validated. The original dashboard and its PBIP are retained as a separate hypothetical training simulation; use this benchmark instead for evidence-based volume planning. No native Power BI Desktop refresh was performed.

## Sources
- Rai et al., *Journal of NeuroInterventional Surgery*, [DOI 10.1136/jnis-2022-019777](https://doi.org/10.1136/jnis-2022-019777), Figure 2 (2015–2021).
- Namphol et al., *Stroke: Vascular and Interventional Neurology*, 2025 conference abstract [DOI 10.1161/svi270000_328](https://doi.org/10.1161/svi270000_328), results (2022).
- CMS [Medicare Inpatient Hospitals by Provider and Service](https://data.cms.gov/provider-summary-by-type-of-service/medicare-inpatient-hospitals/medicare-inpatient-hospitals-by-provider-and-service), data scope and payment definitions.
- [CMS methodology](https://data.cms.gov/sites/default/files/2024-06/MUP_INP_RY24_20240523_Methodology_508.pdf), sections 4–5 (aggregation and limitations).
