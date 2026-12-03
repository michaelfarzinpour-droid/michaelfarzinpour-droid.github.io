-- Retention
SELECT p.region,p.platform,p.variant,COUNT(DISTINCT p.player_id) AS players, COUNT(DISTINCT CASE WHEN e.day_since_signup=1 THEN e.player_id END) AS d1, COUNT(DISTINCT CASE WHEN e.day_since_signup=7 THEN e.player_id END) AS d7, COUNT(DISTINCT CASE WHEN e.day_since_signup=30 THEN e.player_id END) AS d30 FROM players p LEFT JOIN events e ON p.player_id=e.player_id AND e.event='session' GROUP BY 1,2,3;

-- Funnel
SELECT p.region,p.platform,p.variant,COUNT(DISTINCT p.player_id) AS signups, COUNT(DISTINCT CASE WHEN e.event='tutorial_complete' THEN e.player_id END) AS tutorial,COUNT(DISTINCT CASE WHEN e.event='first_quest' THEN e.player_id END) AS quest,COUNT(DISTINCT CASE WHEN e.event='guild_join' THEN e.player_id END) AS guild FROM players p LEFT JOIN events e ON p.player_id=e.player_id GROUP BY 1,2,3;

-- Activity
SELECT p.region,p.platform,p.variant,e.day_since_signup AS day,COUNT(DISTINCT CASE WHEN e.event='session' THEN e.player_id END) AS active,COUNT(DISTINCT CASE WHEN e.event='purchase' THEN e.player_id END) AS payers,SUM(CASE WHEN e.event='purchase' THEN amount ELSE 0 END) AS revenue FROM players p JOIN events e ON p.player_id=e.player_id GROUP BY 1,2,3,4;

-- Calendar
SELECT p.region,p.platform,p.variant,p.signup_day+e.day_since_signup AS calendar_day, COUNT(DISTINCT e.player_id) AS dau FROM players p JOIN events e ON p.player_id=e.player_id WHERE e.event='session' GROUP BY 1,2,3,4;

-- Monthly
SELECT p.region,p.platform,p.variant,COUNT(DISTINCT e.player_id) AS mau FROM players p JOIN events e ON p.player_id=e.player_id WHERE e.event='session' AND p.signup_day+e.day_since_signup BETWEEN 14 AND 43 GROUP BY 1,2,3;

-- Cohort heatmap
WITH base AS (SELECT signup_day,COUNT(*) AS cohort_n FROM players GROUP BY signup_day), active AS (SELECT p.signup_day,e.day_since_signup,COUNT(DISTINCT p.player_id) AS returners FROM players p JOIN events e USING(player_id) WHERE event='session' GROUP BY 1,2) SELECT a.*,b.cohort_n,ROUND(100.0*returners/cohort_n,2) AS retention_pct FROM active a JOIN base b USING(signup_day) ORDER BY 1,2;

-- Progression
WITH milestones AS (SELECT p.player_id,p.platform,MIN(CASE WHEN event='level_clear' THEN day_since_signup END) AS first_clear, SUM(CASE WHEN event='level_attempt' THEN 1 ELSE 0 END) AS attempts,SUM(CASE WHEN event='level_clear' THEN 1 ELSE 0 END) AS clears FROM players p LEFT JOIN events e USING(player_id) GROUP BY 1,2) SELECT platform,COUNT(*) AS players,SUM(attempts) AS attempts,SUM(clears) AS clears,AVG(first_clear) AS avg_first_clear_day, SUM(first_clear IS NULL) AS no_clear FROM milestones GROUP BY 1;

-- Spending ranks
WITH spend AS (SELECT p.player_id,p.platform,COALESCE(SUM(CASE WHEN event='purchase' THEN amount ELSE 0 END),0) AS revenue FROM players p LEFT JOIN events e USING(player_id) GROUP BY 1,2), ranked AS (SELECT *,NTILE(10) OVER(ORDER BY revenue DESC,player_id) AS decile FROM spend) SELECT decile,COUNT(*) AS players, SUM(revenue>0) AS payers, ROUND(SUM(revenue),2) AS revenue FROM ranked GROUP BY decile ORDER BY decile;

-- Experiment
SELECT p.variant, COUNT(DISTINCT p.player_id) AS assigned,COUNT(DISTINCT CASE WHEN e.event='tutorial_complete' THEN e.player_id END) AS completed FROM players p LEFT JOIN events e ON p.player_id=e.player_id GROUP BY 1;

-- Quality
SELECT 'orphan events' AS check_name, COUNT(*) AS failures FROM events e LEFT JOIN players p ON p.player_id=e.player_id WHERE p.player_id IS NULL UNION ALL SELECT 'invalid day',COUNT(*) FROM events WHERE day_since_signup NOT BETWEEN 0 AND 30 UNION ALL SELECT 'duplicate player-day-event',COUNT(*) FROM (SELECT player_id,day_since_signup,event FROM events GROUP BY 1,2,3 HAVING COUNT(*)>1) UNION ALL SELECT 'invalid amount',COUNT(*) FROM events WHERE amount<0 OR (event NOT IN ('purchase','session_minutes') AND amount!=0);