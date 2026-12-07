-- Snowflake-compatible analytical templates; not executed on Snowflake.
-- Load the CSVs to typed tables. Verify timestamp/units and boolean types; synthetic hourly key is scenario_id/hour.
SELECT scenario_id, COUNT(*) AS row_count, COUNT(DISTINCT hour) AS distinct_hours,
 COUNT_IF(ABS(clean + discharge + imports + gas + unserved - load - charge - curtailment)>0.0001) AS balance_errors
FROM hourly_scenarios GROUP BY scenario_id;
SELECT scenario_id,SUM(unserved) AS unserved_mwh,COUNT_IF(unserved>0.000001) AS shortage_hours,MAX(load) AS peak_mw
FROM hourly_scenarios GROUP BY scenario_id ORDER BY unserved_mwh;
SELECT * FROM optimization WHERE feasible=TRUE ORDER BY screen_cost LIMIT 10;
SELECT AVG(unserved) mean_unserved_mwh, PERCENTILE_CONT(0.95) WITHIN GROUP(ORDER BY unserved) p95_unserved_mwh,
 AVG(shortage_hours) mean_shortage_hours,100*COUNT_IF(unserved>0.000001)/COUNT(*) shortage_trial_pct FROM monte_carlo;
WITH dup AS (SELECT resource_id,COUNT(*) n FROM procurement_v4 GROUP BY resource_id)
SELECT p.lse,p.filing,p.resource_id,p.obligation_mw,p.contracted_mw,
 IFF(d.n>1,0,p.verified_mw) AS eligible_verified_mw,
 IFF(d.n>1,'Duplicate review',IFF(p.evidence='Missing','Evidence gap',IFF(p.expected>p.due,'Schedule risk',IFF(p.contracted_mw<p.obligation_mw,'Contract gap','Monitor')))) review_status
FROM procurement_v4 p JOIN dup d USING(resource_id);
SELECT model,AVG(ABS(actual_synthetic_mw-prediction_mw)) mae_mw,SQRT(AVG(POWER(actual_synthetic_mw-prediction_mw,2))) rmse_mw
FROM forecast_holdout GROUP BY model;
