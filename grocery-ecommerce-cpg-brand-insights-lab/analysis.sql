-- SQLite-compatible. Load CSVs into transactions, advertising, experiment.
-- Category share: denominator across every brand.
WITH b AS (SELECT category,brand,SUM(sales) sales,SUM(units) units FROM transactions GROUP BY category,brand)
SELECT *,sales/SUM(sales) OVER(PARTITION BY category) AS category_share FROM b;
-- Brand penetration and repeat rate
WITH c AS (SELECT brand,customer_id,COUNT(DISTINCT order_id) orders FROM transactions GROUP BY brand,customer_id)
SELECT brand,COUNT(*) buyers,COUNT(*)*1.0/(SELECT COUNT(DISTINCT customer_id) FROM transactions) penetration,AVG(CASE WHEN orders>=2 THEN 1.0 ELSE 0 END) repeat_rate FROM c GROUP BY brand;
-- Media performance
SELECT brand,category,SUM(spend) spend,SUM(attributed_sales)/NULLIF(SUM(spend),0) roas,
SUM(clicks)*1.0/NULLIF(SUM(impressions),0) ctr,SUM(conversions)*1.0/NULLIF(SUM(clicks),0) cvr,
SUM(spend)/NULLIF(SUM(clicks),0) cpc FROM advertising GROUP BY brand,category;
-- Availability exception
SELECT * FROM advertising WHERE availability<0.90 ORDER BY availability;
-- Basket affinity
WITH b AS (SELECT DISTINCT order_id,category FROM transactions)
SELECT x.category category_a,y.category category_b,COUNT(*) baskets FROM b x JOIN b y ON x.order_id=y.order_id AND x.category<y.category GROUP BY 1,2;
-- Experiment purchase rates (Python computes interval).
SELECT arm,COUNT(*) n,AVG(CAST(purchase AS REAL)) purchase_rate FROM experiment GROUP BY arm;
