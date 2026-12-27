"""Train churn models on data/telecom_customers.csv and print honest holdout metrics."""
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score, accuracy_score, precision_score, recall_score
df=pd.read_csv("data/telecom_customers.csv"); X=df.drop(columns=["customer_id","churn"]); y=(df.churn=="Yes").astype(int)
cat=X.select_dtypes(exclude="number").columns.tolist(); num=[c for c in X.columns if c not in cat]
pre=ColumnTransformer([("cat",OneHotEncoder(handle_unknown="ignore"),cat),("num",StandardScaler(),num)])
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.25,random_state=42,stratify=y)
for name,clf in [("Logistic Regression",LogisticRegression(max_iter=1000)),("Random Forest",RandomForestClassifier(n_estimators=400,random_state=42,min_samples_leaf=4))]:
    p=Pipeline([("pre",pre),("clf",clf)]).fit(Xtr,ytr).predict_proba(Xte)[:,1]
    print(name, f"ROC-AUC={roc_auc_score(yte,p):.3f} Acc={accuracy_score(yte,p>=.5):.3f} Precision={precision_score(yte,p>=.5):.3f} Recall={recall_score(yte,p>=.5):.3f}")
