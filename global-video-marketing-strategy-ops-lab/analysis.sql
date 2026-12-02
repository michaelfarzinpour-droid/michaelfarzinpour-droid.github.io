-- SQLite: import marketing_data.csv as marketing_data with headers
SELECT region, month, SUM(active_viewers) AS active_viewers,
  1.0*SUM(retained_viewers)/NULLIF(SUM(active_viewers),0) AS retention_rate,
  1.0*SUM(qualified_activations)/NULLIF(SUM(acquired_viewers),0) AS activation_rate,
  1.0*SUM(creator_activated)/NULLIF(SUM(creator_signups),0) AS creator_activation_rate,
  1.0*SUM(marketing_spend)/NULLIF(SUM(qualified_activations),0) AS cost_per_activation
FROM marketing_data GROUP BY region, month ORDER BY region, month;
-- Global monthly snapshot. Do not sum monthly viewers into annual unique users.
SELECT month,SUM(active_viewers),SUM(marketing_spend),
  1.0*SUM(retained_viewers)/NULLIF(SUM(active_viewers),0) AS retention_rate
FROM marketing_data GROUP BY month ORDER BY month;
