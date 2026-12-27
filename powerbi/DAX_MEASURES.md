# DAX Measures
```DAX
Total Customers = COUNTROWS(fact_customers)
Churned Customers = CALCULATE([Total Customers],fact_customers[churn]="Yes")
Churn Rate % = DIVIDE([Churned Customers],[Total Customers])
Avg Monthly Charges = AVERAGE(fact_customers[monthly_charges])
Monthly Revenue at Risk = CALCULATE(SUM(fact_customers[monthly_charges]),fact_customers[churn_risk_score]>0.7)
High Risk Customers = CALCULATE([Total Customers],fact_customers[churn_risk_score]>0.7)
```
