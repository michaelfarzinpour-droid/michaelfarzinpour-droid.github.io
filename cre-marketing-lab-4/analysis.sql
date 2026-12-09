-- Run in SQLite against marketing.sqlite. All non-public tables are synthetic.
PRAGMA foreign_keys=ON;
PRAGMA foreign_key_check;
SELECT COUNT(*) AS profiles,SUM(qualified) AS qualified,SUM(tour) AS tours,SUM(proposal) AS proposals,SUM(signed) AS signed FROM customers;
SELECT COUNT(*) AS invalid_funnel FROM customers WHERE signed>proposal OR proposal>tour OR tour>qualified;
SELECT market,business_segment,COUNT(*) AS eligible FROM customers WHERE consent=1 AND contacted=0 AND urgency>=4 AND qualified=0 GROUP BY market,business_segment ORDER BY eligible DESC;
SELECT channel,SUM(first_touch),SUM(last_touch),SUM(linear_credit) FROM attribution GROUP BY channel;
SELECT customer_id FROM attribution GROUP BY customer_id HAVING ABS(SUM(linear_credit)-1)>0.0000001 OR SUM(first_touch)<>1 OR SUM(last_touch)<>1;
SELECT c.market,e.event_type,COUNT(*) FROM events e JOIN customers c USING(customer_id) GROUP BY c.market,e.event_type;
SELECT month,SUM(qualified) FROM customers GROUP BY month ORDER BY month;
SELECT channel,SUM(spend)/NULLIF(SUM(qualified),0) AS cpqi FROM campaign_v3 WHERE month LIKE '2025-%' GROUP BY channel;
SELECT arm,COUNT(*) AS n,AVG(qualified) AS rate FROM experiment_v3 GROUP BY arm;
SELECT * FROM public_office ORDER BY vacancy_pct DESC;
