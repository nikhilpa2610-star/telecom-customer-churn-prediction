-- Telecom churn SQL. Load data/telecom_customers.csv as table telecom_customers.
SELECT contract, COUNT(*) customers, ROUND(AVG(churn='Yes')*100,2) churn_rate_pct FROM telecom_customers GROUP BY contract ORDER BY churn_rate_pct DESC;
SELECT internet_service, COUNT(*) customers, ROUND(AVG(churn='Yes')*100,2) churn_rate_pct, ROUND(AVG(monthly_charges),2) avg_monthly FROM telecom_customers GROUP BY internet_service;
SELECT CASE WHEN tenure_months<=12 THEN '0-12m' WHEN tenure_months<=24 THEN '13-24m' WHEN tenure_months<=48 THEN '25-48m' ELSE '49m+' END tenure_band,
       COUNT(*) customers, ROUND(AVG(churn='Yes')*100,2) churn_rate_pct FROM telecom_customers GROUP BY tenure_band;
SELECT payment_method, ROUND(AVG(churn='Yes')*100,2) churn_rate_pct FROM telecom_customers GROUP BY payment_method ORDER BY churn_rate_pct DESC;
-- Revenue at risk from high-risk customers (needs customers_with_risk_score.csv as table scored)
SELECT COUNT(*) high_risk, ROUND(SUM(monthly_charges),2) monthly_revenue_at_risk FROM scored WHERE churn_risk_score>0.7;
