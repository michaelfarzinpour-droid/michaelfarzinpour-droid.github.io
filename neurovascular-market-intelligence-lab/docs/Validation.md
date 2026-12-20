# Validation log — December 19, 2026
| Check | Result |
|---|---|
| Python unittest suite | 8 tests passed: scenario ordering, funnel hierarchy, region sum, unique keys, account score bounds, source reference, sensitivity direction and payment arithmetic |
| JavaScript independent calculation parity | 1,080 numeric comparisons passed (72 forecast rows × 15 output metrics) with 1e-5 absolute tolerance |
| JavaScript view generation and filter state | 10 view functions generated content; test scenario, region, company and segment states matched expected values and download targets existed |
| PBIP/PBIR public JSON schema checks | 46 files validated against published Microsoft schemas; report page IDs and semantic column/measure references checked |
| Power BI model | model.bim parsed and references checked; TMSL import, DAX execution, M refresh, actual visual rendering and PBIX compilation not verified; requires Windows Desktop |
| Browser | Local Chromium executable missing; installation blocked by environment. Included browser smoke-test script not executed; DOM rendering and visual inspection pending. |

Functional browser preview is separate from native Power BI. Passing schema validation is not evidence of successful Desktop loading. No observed market data, clinical, commercial or reimbursement accuracy validation has been performed.
