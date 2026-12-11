-- SQLite: load customer_joined_synthetic.csv as customers and market_panel_synthetic.csv as market.
SELECT segment, COUNT(*) AS n, ROUND(100.0*AVG(satisfied),2) AS satisfaction_pct,
       ROUND(100.0*AVG(repeat_90d),2) AS repeat_pct
FROM customers GROUP BY segment ORDER BY segment;
SELECT segment, ROUND(100.0*SUM(weight*satisfied)/SUM(weight),2) AS weighted_satisfaction
FROM customers GROUP BY segment;
SELECT category, CASE WHEN week<=13 THEN 'early' WHEN week>=40 THEN 'late' END AS period,
       ROUND(100.0*SUM(fictional_retailer_sales)/SUM(covered_sales),2) AS covered_share_pct
FROM market WHERE week<=13 OR week>=40 GROUP BY category,period;
