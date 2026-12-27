# 📞 Telecom Customer Churn Analysis & Prediction
        Which customers will leave, why, and how much revenue is at risk? EDA + SQL + two ML models + Power BI-ready dashboard.

        ![Dashboard](images/dashboard_preview.png)

        ## Data (honest disclosure)
        **Synthetic data, seed=42**, generated to mirror the well-known telecom churn schema: **7,043 customer records** with tenure, contract, internet service, support/security add-ons, charges and churn label. Not real company data.

        ## Results (computed, 75/25 stratified holdout)
        | Model | ROC-AUC | Accuracy | Precision | Recall | F1 |
        |---|---|---|---|---|---|
        | Logistic Regression | 0.830 | 75.5% | 68.3% | 57.5% | 62.4% |
        | Random Forest | 0.814 | 75.4% | 70.1% | 53.0% | 60.4% |

        Overall churn rate **35.5%**, average tenure 33.4 months, average monthly charges $62.55.
        **1062 customers** score >0.70 churn risk — the retention call-list (`data/customers_with_risk_score.csv`).

        **Churn by contract:**
        | Contract | Churn rate |
        |---|---|
        | Month-to-month | 45.2% |
| One year | 28.7% |
| Two year | 17.3% |

        Key drivers: month-to-month contract, low tenure, fibre-optic + high monthly charges, no tech support / online security, electronic-check payment.

        ## Run
        ```bash
        pip install -r requirements.txt
        python src/train_model.py
        ```
        ## Power BI
        `powerbi/fact_customers.csv` + `DAX_MEASURES.md` + `DATA_MODEL.md`; assemble .pbix in Power BI Desktop (preview in dashboard_preview.png).
        ## Tech stack
        Python, Pandas, scikit-learn, SQL, Power BI (DAX)
