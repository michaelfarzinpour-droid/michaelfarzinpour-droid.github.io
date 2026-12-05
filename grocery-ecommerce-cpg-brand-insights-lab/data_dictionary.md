# Data dictionary
transactions.csv: synthetic order lines; order_id, customer_id, week (1–52), market, category, brand, units, price USD/unit, promotion (10% price discount), sales net USD. All order lines share customer, week and market. Six illustrative advertised accounts plus Other brands.
advertising.csv: synthetic week-market-category-brand cells; impressions, clicks, spend USD, conversions, attributed_sales USD, availability (fraction). Independently generated, not linked at person or transaction level.
experiment.csv: randomized synthetic arm assignment for 6,000 distinct experimental IDs; purchase boolean. Independent from sales data. 
half_year_scorecard.csv: brand-category-half totals, distinct buyers and orders, promotion share. Distinct counts cannot be added across groups.
scorecard.csv: brand-category sales, units, category share and attributed media metrics. Missing advertising metrics for Other brands reflect unavailable media data.
weekly_alerts.csv: week, brand, category, sales, trailing four-week average, proportional deviation. Reports up to 60 most negative deviations where absolute change >25%.
public_grocery_rules.csv: observed categories, number of co-purchases, proportion of all baskets containing both (support), conditional probability of consequent given antecedent (confidence), confidence divided by consequent base probability (lift).
tableau_ready.csv: common week/market/category/brand grain, synthetic sales and media measures; media nulls are not zero. Aggregation: SUM(sales), SUM(spend), SUM(attributed_sales)/SUM(spend). Do not average ratios. Share denominator includes all brands in scope.
