import sqlite3
import pandas as pd

conn = sqlite3.connect("fraud.db")

df = pd.read_sql("SELECT * FROM transactions", conn)

df["high_value"] = df["order_value"] > 3000
df["new_user"] = df["days_since_signup"] < 7

df.to_sql("features", conn, if_exists="replace", index=False)

conn.close()
print("Features created")