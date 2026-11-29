-- Import exported CSV into audience(id,segment,channel,genre,hours,active,renew,respond,rating)
SELECT segment, COUNT(*) AS n, AVG(1.0*renew) AS retention, AVG(1.0*active) AS activation,
AVG(CASE WHEN respond=1 THEN CASE WHEN rating>=4 THEN 1.0 ELSE 0.0 END END) AS csat
FROM audience GROUP BY segment;
SELECT channel, COUNT(*) AS n, AVG(1.0*renew) AS retention FROM audience GROUP BY channel;
-- Import longitudinal CSV into subscriber_month(id,month,segment,channel,active,watch_hours)
SELECT month,segment,COUNT(*) AS original_cohort, SUM(active) AS retained,
AVG(1.0*active) AS retention, AVG(watch_hours) AS hours_per_original_subscriber
FROM subscriber_month GROUP BY month,segment ORDER BY month,segment;
