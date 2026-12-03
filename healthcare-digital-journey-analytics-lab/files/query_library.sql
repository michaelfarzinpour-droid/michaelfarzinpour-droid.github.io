-- quarterly scorecard
SELECT quarter,count(*) journeys,sum(book) bookings,sum(visit) completed,1.0*sum(book)/count(*) rate FROM rows GROUP BY quarter;

-- channel performance
SELECT channel,count(*) journeys,sum(book) booked,sum(spend) spend,sum(spend)/nullif(sum(book),0) cpb FROM rows GROUP BY channel;

-- specialty funnel
SELECT specialty,sum(search) searches,sum(start) starts,sum(book) booked,sum(visit) visits FROM rows GROUP BY specialty;

-- device friction
SELECT device,sum(start) starts,sum(book) booked,1.0*sum(book)/nullif(sum(start),0) completion FROM rows GROUP BY device;

-- source duplicate events
SELECT event_id,count(*) n FROM events GROUP BY event_id HAVING count(*)>1;

-- canonical booking bridge
SELECT count(*) raw_events,count(DISTINCT event_id) distinct_events FROM events WHERE event_type='appointment_booked';

-- invalid funnel
SELECT journey_id FROM rows WHERE visit>book OR book>start OR start>search;

-- duplicate journey grain
SELECT journey_id,count(*) n FROM rows GROUP BY journey_id HAVING count(*)>1;

-- CRM coverage
SELECT matched,count(*) n FROM crm GROUP BY matched;

-- CRM orphan
SELECT c.journey_id FROM crm c LEFT JOIN rows r ON c.journey_id=r.journey_id WHERE r.journey_id IS NULL;

-- unlinked bookings
SELECT count(*) n FROM rows r JOIN crm c ON r.journey_id=c.journey_id WHERE r.book=1 AND c.matched=0;

-- provider reference
SELECT a.appointment_id FROM appointments a LEFT JOIN providers p ON a.provider_id=p.provider_id WHERE p.provider_id IS NULL;

-- appointment count
SELECT count(*) appointments,sum(completed) completed FROM appointments;

-- appointment join check
SELECT r.journey_id FROM rows r LEFT JOIN appointments a ON r.journey_id=a.journey_id WHERE r.book=1 AND a.appointment_id IS NULL;

-- search diagnostics
SELECT specialty,sum(search) searches,sum(zero_results) zero_results,sum(profile) profile_views FROM rows GROUP BY specialty;

-- wait time
SELECT p.specialty,avg(a.wait_days) mean_wait FROM appointments a JOIN providers p USING(provider_id) GROUP BY p.specialty;

-- telehealth completion
SELECT telehealth,count(*) bookings,sum(completed) completed FROM appointments GROUP BY telehealth;

-- experiment ITT
SELECT variant,count(*) assigned,sum(book) bookings,1.0*sum(book)/count(*) rate FROM rows GROUP BY variant;

-- first-touch credits
SELECT first_touch,sum(visit) credit FROM rows GROUP BY first_touch;

-- last-touch credits
SELECT last_touch,sum(visit) credit FROM rows GROUP BY last_touch;

-- linear credits
SELECT channel,sum(credit) credit FROM (SELECT first_touch channel,0.5*visit credit FROM rows UNION ALL SELECT last_touch,0.5*visit FROM rows) GROUP BY channel;

-- event taxonomy
SELECT event_type,count(*) n FROM events GROUP BY event_type;

-- sessionization 30 min anonymous
WITH x AS (SELECT anonymous_id,timestamp,lag(timestamp) OVER(PARTITION BY anonymous_id ORDER BY timestamp) prev FROM events WHERE event_type!='visit_completed') SELECT sum(CASE WHEN prev IS NULL OR (julianday(timestamp)-julianday(prev))*1440>30.00001 THEN 1 ELSE 0 END) sessions FROM x;

-- repeat identities
SELECT person_id,count(*) n FROM rows GROUP BY person_id HAVING count(*)>1;

-- scheduling errors
SELECT device,sum(error) errors,sum(start) starts FROM rows GROUP BY device;