-- SQLite-compatible SQL; import chapter_sessions.csv as chapter_sessions.
-- One record per exposed player/chapter; completion uses exposed players as denominator.
SELECT chapter, difficulty, COUNT(*) AS exposed,
SUM(completed) AS completed, 1.0*SUM(completed)/COUNT(*) AS completion_rate,
AVG(deaths) AS deaths_per_exposure, AVG(minutes) AS mean_minutes
FROM chapter_sessions GROUP BY chapter,difficulty;
-- Investigate friction association; observational only.
SELECT chapter, CASE WHEN deaths >= 3 THEN '3+' ELSE '0-2' END AS deaths_band,
COUNT(*) AS exposed, AVG(1.0*completed) AS completion_rate
FROM chapter_sessions GROUP BY chapter,deaths_band;
-- Import telemetry_events.csv as telemetry_events. QA: expected zero returned rows.
SELECT event_id,COUNT(*) AS n FROM telemetry_events GROUP BY event_id HAVING n>1;
SELECT * FROM telemetry_events WHERE player_id IS NULL OR player_id='' OR elapsed_seconds<0
OR chapter NOT IN ('Arrival','Flooded Quarter','Signal Tower','The Crossing','Last Light');

-- Encounter checkpoint funnel. The generated extension splits original deaths.
WITH checkpoints AS (
 SELECT chapter, checkpoint, COUNT(*) AS exposed,
 SUM(completed) AS completed, AVG(deaths) AS mean_deaths
 FROM encounters GROUP BY chapter,checkpoint
)
SELECT *, 1.0*completed/exposed AS completion_rate,
 RANK() OVER (PARTITION BY chapter ORDER BY mean_deaths DESC) AS friction_rank
FROM checkpoints;
-- Join chapter-level outcomes and narrative extension one to one.
SELECT s.chapter, s.difficulty, COUNT(*) AS exposed,
 SUM(n.dialogue_skips)*1.0/NULLIF(SUM(n.dialogue_opportunities),0) AS skip_rate,
 AVG(s.completed*1.0) AS completion_rate
FROM chapter_sessions s JOIN narrative_accessibility n ON s.session_id=n.session_id
GROUP BY s.chapter,s.difficulty;
-- Join integrity check: expected zero rows.
SELECT s.session_id,COUNT(n.session_id) AS matches
FROM chapter_sessions s LEFT JOIN narrative_accessibility n ON s.session_id=n.session_id
GROUP BY s.session_id HAVING matches<>1;
