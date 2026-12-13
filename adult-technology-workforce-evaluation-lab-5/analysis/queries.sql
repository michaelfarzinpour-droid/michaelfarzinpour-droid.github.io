-- SQLite synthetic CRM extract. Run against data/synthetic_crm.sqlite.
-- 1. Enrollment/completion by region
SELECT s.region, COUNT(*) AS enrolled, AVG(l.completed) AS completion_rate, AVG(l.credential_earned) AS credential_rate FROM learners l JOIN sites s USING(site_id) GROUP BY s.region;
-- 2. Longitudinal follow-up; AVG ignores NULL, retain zeros for unemployment
SELECT followup_month, COUNT(*) AS eligible, SUM(responded) AS respondents, AVG(responded) AS coverage, AVG(employed) AS observed_employment, AVG(tech_employed) AS observed_tech_employment FROM followups GROUP BY followup_month;
-- 3. Duplicate exception queue
SELECT learner_id, followup_month, COUNT(*) AS duplicate_count FROM followups GROUP BY learner_id,followup_month HAVING COUNT(*)>1;
-- 4. Orphans
SELECT f.learner_id FROM followups f LEFT JOIN learners l USING(learner_id) WHERE l.learner_id IS NULL;
-- 5. 12-month modality outcomes; suppress small groups
SELECT modality, COUNT(*) eligible, SUM(responded) respondents, CASE WHEN SUM(responded)>=30 THEN AVG(employed) END AS employment_rate FROM learners JOIN followups USING(learner_id) WHERE followup_month=12 GROUP BY modality;
-- 6. Coaching offer completion contrast
SELECT coaching_offer, COUNT(*) AS assigned, AVG(completed) AS completion FROM learners GROUP BY coaching_offer;
-- 7. Extreme missing-outcome bounds by assignment
SELECT coaching_offer, COUNT(*) n, SUM(responded) respondents, SUM(employed)*1.0/COUNT(*) AS lower_bound, (SUM(employed)+SUM(1-responded))*1.0/COUNT(*) AS upper_bound FROM learners JOIN followups USING(learner_id) WHERE followup_month=12 GROUP BY coaching_offer;
-- 8. Unexpected outcomes for nonrespondents
SELECT * FROM followups WHERE responded=0 AND (employed IS NOT NULL OR annual_earnings IS NOT NULL OR tech_employed IS NOT NULL OR still_in_same_job IS NOT NULL);
-- 9. Track/cohort data readiness
SELECT track, cohort_month, COUNT(*) n, SUM(completed) completions FROM learners GROUP BY track,cohort_month ORDER BY cohort_month,track;
-- 10. Fictional theme inventory, not prevalence
SELECT source_type,theme,COUNT(*) AS scripted_excerpts FROM qualitative GROUP BY source_type,theme;
-- V5 supplemental queries 11–35; all use SQLite, not actual Salesforce.
-- 11. Cohort denominator
SELECT cohort_month,COUNT(*) n FROM learners GROUP BY cohort_month;
-- 12. Site completion
SELECT site_id,COUNT(*) n,AVG(completed) rate FROM learners GROUP BY site_id;
-- 13. Track credential
SELECT track,COUNT(*) n,AVG(credential_earned) rate FROM learners GROUP BY track;
-- 14. Baseline barrier
SELECT baseline_barrier,COUNT(*) n,AVG(completed) rate FROM learners GROUP BY baseline_barrier;
-- 15. Prior tech experience
SELECT prior_tech_experience,COUNT(*) n,AVG(completed) rate FROM learners GROUP BY prior_tech_experience;
-- 16. Age-band follow-up
SELECT age_band,COUNT(*) eligible,SUM(responded) observed FROM learners JOIN followups USING(learner_id) WHERE followup_month=12 GROUP BY age_band;
-- 17. Race/ethnicity outcome suppression
SELECT race_ethnicity,SUM(responded) n,CASE WHEN SUM(responded)>=30 THEN AVG(employed) END rate FROM learners JOIN followups USING(learner_id) WHERE followup_month=12 GROUP BY race_ethnicity;
-- 18. Gender outcome suppression
SELECT gender,SUM(responded) n,CASE WHEN SUM(responded)>=30 THEN AVG(employed) END rate FROM learners JOIN followups USING(learner_id) WHERE followup_month=12 GROUP BY gender;
-- 19. Missing follow-up by region
SELECT region,followup_month,SUM(1-responded) missing FROM sites JOIN learners USING(site_id) JOIN followups USING(learner_id) GROUP BY region,followup_month;
-- 20. Earnings mean including observed zero
SELECT followup_month,AVG(annual_earnings) respondent_mean FROM followups GROUP BY followup_month;
-- 21. Credential logic exceptions
SELECT learner_id FROM learners WHERE credential_earned>completed;
-- 22. Wave completeness
SELECT learner_id,COUNT(*) waves FROM followups GROUP BY learner_id HAVING COUNT(*)<>3;
-- 23. Employment consistency
SELECT learner_id,followup_month FROM followups WHERE tech_employed>employed;
-- 24. Transition counts
SELECT * FROM employment_transitions ORDER BY from_month,to_month,from_employed,to_employed;
-- 25. Rollout exposure
SELECT early,post,COUNT(*) n,AVG(practice_completion) rate FROM quasi_rollout GROUP BY early,post;
-- 26. Rollout pre-period check
SELECT COUNT(*) unexpected FROM quasi_rollout WHERE post=0 AND exposed=1;
-- 27. Monthly rollout trend
SELECT early,cohort_month,AVG(practice_completion) rate FROM quasi_rollout GROUP BY early,cohort_month;
-- 28. CRM staging count
SELECT COUNT(*) staged,COUNT(DISTINCT learner_id) unique_learners FROM crm_staging;
-- 29. CRM unknown campus
SELECT row_id FROM crm_staging LEFT JOIN sites USING(site_id) WHERE sites.site_name IS NULL;
-- 30. CRM invalid cohort
SELECT row_id FROM crm_staging WHERE cohort_month NOT BETWEEN 1 AND 36;
-- 31. CRM duplicate record list
SELECT learner_id,COUNT(*) rows FROM crm_staging GROUP BY learner_id HAVING COUNT(*)>1;
-- 32. CRM exceptions by type
SELECT issue,COUNT(*) n FROM crm_exceptions GROUP BY issue;
-- 33. CRM incremental window (synthetic day watermark)
SELECT * FROM crm_staging WHERE updated_day>900 AND updated_day<=1080 ORDER BY updated_day,row_id;
-- 34. Response model diagnostics
SELECT responded,MIN(response_probability) min_p,AVG(response_probability) mean_p,MAX(response_probability) max_p FROM response_model GROUP BY responded;
-- 35. Qualitative coverage (scripted only)
SELECT reference_theme,stance,COUNT(*) fictional_vignettes FROM qualitative_v5 GROUP BY reference_theme,stance;
