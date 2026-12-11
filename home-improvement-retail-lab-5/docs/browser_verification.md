# Version 5.0 — Chromium browser verification

Date: December 10, 2026 (Pacific time). Chromium 144.0.7559.96, Playwright, headless.

**31/31 checks passed**, including exhaustive 35 market and 80 customer filter combinations. Two customer cuts were correctly suppressed. The actual Chromium engine rendered the dashboard with the shipped results.js inlined into the unmodified HTML structure, using Playwright set_content; file:// and localhost HTTP navigation were blocked by browser administrative policy. No policy changes were made. Actual hosted loading, external links and local resource navigation remain unverified; 18 unique relative resource paths were checked on disk. The generated CSV was downloaded and parsed in Chromium. Keyboard test covered a single select control, not a complete accessibility audit. The two wording corrections clarify public-source evidence and the baseline conjoint module.

| Test | Result |
|---|---|
| Dashboard rendered via inline page content | PASS |
| 22 sections | PASS |
| 50 analytical checks displayed | PASS |
| 22 generated navigation links | PASS |
| Navigation scrolls to final module | PASS |
| All 35 market filter combinations | PASS |
| All 80 customer filter combinations | PASS |
| Weighted filter All | PASS |
| Weighted filter DIY | PASS |
| Weighted filter Pro | PASS |
| Weighted filter DIFM | PASS |
| Default pilot economics | PASS |
| Negative pilot economics | PASS |
| Empty economics input validation | PASS |
| Supplier A | PASS |
| Supplier B | PASS |
| Supplier C | PASS |
| Budget change 8000 | PASS |
| Budget change 10000 | PASS |
| Budget change -1 | PASS |
| All 15 recommended decisions | PASS |
| Incorrect decision feedback | PASS |
| CSV export works | PASS |
| Scenario reset | PASS |
| All local resource files exist | PASS |
| Desktop no document horizontal overflow | PASS |
| Mobile no document horizontal overflow | PASS |
| Keyboard select navigation | PASS |
| Executive HTML opens | PASS |
| Dashboard initializes in fresh tab | PASS |
| No uncaught JavaScript errors | PASS |

Original 50 analytical assertions are separate from these 31 browser verification checks. No GitHub deployment or native PowerPoint rendering performed.
