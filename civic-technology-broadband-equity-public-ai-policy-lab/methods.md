# Methods and evidence register
All observations are deterministic synthetic planning zones; not FCC or Census observations. Availability and subscriptions are generated separately with subscription constrained below availability for demonstration only. This is not necessarily true of independently measured real datasets. Aggregate percentages use household denominators. The difference is percentage points, not causal attribution. Tile positions are schematic. No inference or confidence intervals are warranted for fabricated populations.

## Public evidence
- FCC National Broadband Map documentation: https://help.bdc.fcc.gov/hc/en-us/articles/13532984820379-What-s-on-the-National-Broadband-Map — provider-reported availability, not uptake.
- 2024 ACS B28002 variable definitions: https://api.census.gov/data/2024/acs/acs5/groups/B28002.html — household subscriptions, not infrastructure availability. For actual analysis retain margins of error, vintages and geographic identifiers.
- NIST AI RMF core: https://airc.nist.gov/airmf-resources/airmf/5-sec-core/ — Govern, Map, Measure, Manage. Voluntary framework; not certification.

Direct data retrieval unavailable. Production next steps: obtain FCC location-level data and appropriate access permissions, aggregate to validated boundaries, join compatible ACS geography, investigate challenges and uncertainty, confirm affordability with residents. Use real GIS only after validating geometries.

Fiscal assumptions: capex at year zero, annual operating costs at year end, five-year horizon, 4% illustrative discount rate, no residual value, 1,800 incremental households assumed, not estimated. Procurement scores are fictional; mandatory gates precede weighting. AI coding assistance is disclosed; validate outputs independently before use.

## Version 4 public evidence
Four county estimates manually transcribed from NIH HDPulse (2020–2024 ACS): https://hdpulse.nimhd.nih.gov/data-portal/physical/table?age=001&age_options=ageall_1&demo=00235&demo_options=broadband_1&physicaltopic=006&physicaltopic_options=physical_2&race=00&race_options=raceall_1&sex=%2A&sex_options=sexboth_1&statefips=06&statefips_options=area_states
Subscribing household counts are published counts; rates rounded to one decimal. No margins of error retrieved. County-seat reference coordinates are approximate and are not administrative boundaries. No FCC location data, spatial joins, polygon GIS, React or Mapbox implementation. Original synthetic zones remain unchanged.
