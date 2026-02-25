import sqlite3
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

conn = sqlite3.connect("fraud.db")
df = pd.read_sql("SELECT * FROM features", conn)

X = df[["order_value","refund","multiple_accounts","days_since_signup"]]
y = df["fraud"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = LogisticRegression()
model.fit(X_train, y_train)

accuracy = model.score(X_test, y_test)
print("Model accuracy:", accuracy)

import joblib
joblib.dump(model, "fraud_model.pkl")