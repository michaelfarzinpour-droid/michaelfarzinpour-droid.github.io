-- Snowflake-compatible template: load CSV into typed tables first.
-- Hourly reference data are synthetic; one row per hour, all energy columns MWh over 1 hour.
SELECT COUNT(*) n, COUNT(DISTINCT hour) unique_hours,
 SUM(IFF(ABS(clean+discharge+imports+gas+unserved-load-charge-curtailment)>0.000001,1,0)) balance_errors
FROM hourly_reference;
SELECT SUM(load) load_mwh, MAX(load) peak_mw, SUM(unserved) unserved_mwh,
 COUNT_IF(unserved>0.000001) shortage_hours, SUM(cost) variable_cost_usd,
 SUM(emissions) emissions_t, SUM(curtailment) curtailed_mwh,
 100*(1-(SUM(gas)+SUM(imports)+SUM(unserved))/NULLIF(SUM(load),0)) clean_served_pct
FROM hourly_reference;
SELECT project, technology, contracted_mw, online_verified_mw,
 CASE WHEN expected>due THEN 'Schedule risk' WHEN evidence='Missing' THEN 'Evidence gap'
 WHEN evidence='Verified' AND online_verified_mw=contracted_mw THEN 'Verified online' ELSE 'Monitor' END AS review_status
FROM oversight ORDER BY due;
-- CEC published observation, not annual retail sales compliance:
SELECT period, hours_clean_generation_meets_published_caiso_demand,
 days_with_any_clean_interval, coverage FROM cec_observations ORDER BY period;
