import joblib
import sqlite3
import pandas as pd

model = joblib.load("fraud_model.pkl")

conn = sqlite3.connect("fraud.db")
df = pd.read_sql("SELECT * FROM features", conn)

X = df[["order_value","refund","multiple_accounts","days_since_signup"]]
df["risk_score"] = model.predict_proba(X)[:,1]

df.to_sql("risk_table", conn, if_exists="replace", index=False)

conn.close()
print("Risk scores generated")