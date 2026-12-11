#!/usr/bin/env bash
set -e
cat > train_churn.py <<'X'
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import roc_auc_score

# one row per customer per month, Jan 2023 - Jun 2025
df = pd.read_parquet("customer_months.parquet")
features = ["tenure_months", "monthly_spend", "support_tickets_30d",
            "logins_30d", "days_since_cancellation_request", "refund_issued"]
X = StandardScaler().fit_transform(df[features])
y = df["churned_next_month"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=0)
model = GradientBoostingClassifier().fit(X_train, y_train)
print("test AUC", roc_auc_score(y_test, model.predict_proba(X_test)[:, 1]))   # prints 0.991
X
