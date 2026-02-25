import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("fraud.db")
df = pd.read_sql("SELECT risk_score FROM risk_table", conn)

plt.figure()
plt.hist(df["risk_score"], bins=20)
plt.title("Risk Score Distribution")
plt.show()

conn.close()