-- Execute against results/review.sqlite. Synthetic data only.
SELECT year, COUNT(*) n, SUM(exposure) exposure, SUM(noncat_claim_count) claims, SUM(noncat_paid_loss) loss, SUM(earned_premium) premium FROM policy_year GROUP BY year;
SELECT policy_year_id, COUNT(*) n FROM policy_year GROUP BY policy_year_id HAVING COUNT(*)>1;
SELECT region, SUM(noncat_claim_count) observed, SUM(predicted_claims) predicted, SUM(noncat_claim_count)/NULLIF(SUM(predicted_claims),0) oe FROM holdout GROUP BY region;
SELECT score_band, SUM(noncat_claim_count) observed, SUM(predicted_claims) predicted FROM holdout GROUP BY score_band ORDER BY score_band;
SELECT peril, COUNT(*) event_count, SUM(gross_loss)/20000.0 aal FROM event_catalog GROUP BY peril;
SELECT trial, SUM(gross_loss) annual_gross, MAX(gross_loss) max_event FROM event_catalog GROUP BY trial ORDER BY annual_gross DESC LIMIT 10;
SELECT factor, attachment, "limit", aal, expected_recovery, retained_aal, illustrative_ncor, rate_change FROM scenarios ORDER BY factor, attachment;
SELECT factor, attachment FROM scenarios WHERE ABS(aal-expected_recovery-retained_aal)>0.01 OR ABS(ceded_premium-expected_recovery-illustrative_ncor)>0.01;
