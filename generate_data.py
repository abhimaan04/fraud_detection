import pandas as pd
import random
from datetime import datetime, timedelta

data = []

for i in range(5000):
    user_id = random.randint(1000, 1100)
    order_value = random.randint(100, 5000)
    refund = random.choice([0, 1])
    multiple_accounts = random.choice([0, 1])
    days_since_signup = random.randint(1, 100)

    fraud = 1 if (refund == 1 and order_value > 3000) or multiple_accounts else 0

    data.append([
        user_id,
        order_value,
        refund,
        multiple_accounts,
        days_since_signup,
        fraud
    ])

df = pd.DataFrame(data, columns=[
    "user_id","order_value","refund",
    "multiple_accounts","days_since_signup","fraud"
])

df.to_csv("transactions.csv", index=False)
print("Dataset created")