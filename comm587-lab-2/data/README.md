# Data provenance and dictionary

**Observed historical data:** ANES 1996 teaching subset distributed with statsmodels (public-domain designation in package metadata). Source: https://www.statsmodels.org/devel/datasets/generated/anes96.html ; original study https://electionstudies.org/data-center/1996-time-series-study/ . Extracted five variables from 944 rows; political preference variables intentionally excluded. No survey weights or design identifiers in teaching extract. The generated IDs are row numbers, not official identifiers. Historical observations cannot describe today's population. Follow ANES terms; do not attempt reidentification.

| Field | Meaning |
|---|---|
| id | Generated row number |
| TVnews | Number of times per week watching television news, 0–7 |
| age | Age in years |
| educ | Ordinal schooling code 1–7 (5+ college degree) |
| income | Ordered household income code 1–24, not dollars |
| popul | Census place population in thousands |
| daily | Derived TVnews == 7, operationalized as daily exposure |
| age_band | 18–34, 35–54, 55+ |
| college | Derived educ >= 5 |
| income_band | Derived ordinal categories 1–13, 14–18, 19–24 |

**Synthetic experiment:** 2,400 simulated participants, balanced randomized arm labels with seed 587; generated conversion probabilities .24 and .30. `id` synthetic row number; `arm` control or plain_language; `converted` binary. No real campaign, participant, or intervention. Source code `src/prepare_data.py`.


## Public aggregate case: ACS broadband access
`acs2021_broadband.csv` contains 17 selected aggregate estimates manually transcribed from U.S. Census Bureau, *Computer and Internet Use in the United States: 2021*, ACS-56 (June 2024), Table 1, printed p. 4: https://www2.census.gov/library/publications/2024/demo/acs-56.pdf . Checked against the original table image. `households_thousands` is a rounded estimated population total in thousands, **not** a sample size; `broadband_pct` is the published percent; `moe90_pp` is the published 90% margin of error in percentage points. `dimension` is a teaching grouping; groups across dimensions overlap, and some partitions are incomplete. Do not add across groups, reconstruct individuals, apply binomial standard errors using the household total, or join to ANES individuals. Estimates describe 2021, not current access, and broadband subscription is not observed usage or digital literacy.
