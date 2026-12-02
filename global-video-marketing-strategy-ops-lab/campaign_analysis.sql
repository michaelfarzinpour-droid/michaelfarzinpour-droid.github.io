-- SQLite: import campaign_records.csv as campaign_records, preserve numeric types.
SELECT market,channel,segment,COUNT(*) AS assigned,
 AVG(1.0*activated) AS activation_rate,
 SUM(retained)*1.0/NULLIF(SUM(activated),0) AS retained_among_activated,
 SUM(cost_usd)/NULLIF(SUM(activated),0) AS cpa
FROM campaign_records GROUP BY market,channel,segment;
SELECT market,arm,COUNT(*) AS assigned,SUM(activated) AS activations,
 AVG(1.0*activated) AS activation_rate,AVG(1.0*complaint) AS complaint_rate,
 SUM(cost_usd)/NULLIF(SUM(activated),0) AS cpa
FROM campaign_records GROUP BY market,arm;
SELECT arm,COUNT(*) AS assigned,AVG(1.0*activated) AS activation_rate,
 AVG(1.0*complaint) AS complaint_rate,SUM(cost_usd)/NULLIF(SUM(activated),0) AS cpa
FROM campaign_records GROUP BY arm;
