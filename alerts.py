import sqlite3
import pandas as pd

conn = sqlite3.connect("fraud.db")
df = pd.read_sql("SELECT * FROM risk_table", conn)

high_risk = df[df["risk_score"] > 0.8]

for _, row in high_risk.iterrows():
    print(f"ALERT: High risk user {row['user_id']}")

conn.close()