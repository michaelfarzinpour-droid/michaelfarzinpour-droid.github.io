# Dashboard implementation specification
**Theme:** light background, dark navy headings, teal accent; labels must include annual USD, procedures, fictional/public or scenario. Power BI source pages use standard built-in visuals. Rebuild manually with CSVs if Desktop reports version errors.

| Page | Slicers | Key measures and visuals |
|---|---|---|
| Market sizing | Market[Scenario], [Year], [Region] | Cards Annual procedures, Annual TAM USD, Annual SAM USD, Annual market USD; clustered bar by Region and TAM/SAM/market; selection/funnel table |
| Volume forecast | Market[Region], [Scenario] | Line charts Year / Scenario / Annual market USD, Annual procedures; CAGR, units, weighted implied price, company proxy cards |
| Account segmentation | Accounts[Region], [Segment], [Tier] | Cards count, investigate count, average priority, sample volume; segment bar and account detail table |
| Reimbursement | Reimbursement[Case] | Single-case calculated payment and partial balance cards; table with operating base, weight, wage, costs and results. Explicit synthetic labels. |
| Competitive evidence | Competitors[Company], [Category] | Product count, public product and research question table; source register table. No clinical outcome ranks or share. |

Relationship: Sources[SourceID] (1) → Competitors[SourceID] (many), single direction. Leave Market, Accounts, Reimbursement, Sensitivity disconnected because grains differ; never join fictional accounts to the national model. Select columns as "Do not summarize" in detail tables. Include the methodology/source register alongside published views. Set single-select scenario/year slicers for annual reporting where needed. On Forecast page, permit multiple scenarios only for chart legend; card measures default Base/2031.
