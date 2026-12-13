# Data dictionary
All records synthetic except source register and descriptive policy context.
- `feeders.csv`: feeder ID and fictional area; thermal, voltage and protection proxy capacities in kW; load headroom kW; minimum export planning proxy kW.
- `applications.csv`: unique application ID; feeder and area; technology; generation nameplate kW; storage kWh; requested export and import kW; binary complete/equipment-documentation flags; assumed jurisdiction; fictional flexible-eligibility and priority-area flags; base handling days; line/service extension indicators (illustrative intake flags, not tariff determinations).
- `scenario_results.csv`: application and policy keys; status (candidate for review, engineering referral, documentation hold, jurisdiction review); mode; allocated directional kW; modeled days; illustrative cost USD. Blank time/cost = not modeled.
- `policy_summary.csv`: counts by status; conditional count subset of candidates; total reserved directional kW; median of timed records; timed count; sum of modeled costs; priority and other group candidate percentage.
- `sensitivity.csv`: margin, export fraction and cost multiplier with policy summary fields.
- `validation.csv`: programmed check and pass status.
- `source_register.csv`: official entry-point reference links, use, review date and authority limitation.
- `cases.json`: fictional scenarios, response choices, correct response index (zero-based), feedback and source IDs.
