import pandas as pd
import numpy as np

np.random.seed(99)
dates = pd.date_range("2024-01-01", "2024-12-31", freq="D")

categories = {
    "Rent": (15000, 0.02, "fixed"),
    "Groceries": (350, 0.4, "daily"),
    "Utilities": (2500, 0.15, "monthly"),
    "Transport": (150, 0.5, "frequent"),
    "Dining Out": (450, 0.6, "frequent"),
    "Entertainment": (600, 0.7, "occasional"),
    "Shopping": (1200, 0.8, "occasional"),
    "Healthcare": (800, 0.9, "occasional"),
    "Subscriptions": (199, 0.05, "monthly"),
    "Savings/Investment": (8000, 0.1, "monthly"),
}

payment_modes = ["UPI", "Credit Card", "Debit Card", "Cash", "Net Banking"]

rows = []
txn_id = 1
for d in dates:
    for cat, (base_amt, variability, freq_type) in categories.items():
        if freq_type == "fixed" and d.day == 1:
            amt = base_amt
            rows.append(_ := None)
            rows.pop()
        if freq_type == "fixed":
            if d.day == 1:
                rows.append({"TransactionID": txn_id, "Date": d, "Category": cat,
                              "Amount": round(base_amt,2), "PaymentMode": "Net Banking"})
                txn_id += 1
        elif freq_type == "monthly":
            if d.day == np.random.choice([1,2,3]) if d.day <=3 else False:
                pass
            if d.day == 5:
                amt = max(50, np.random.normal(base_amt, base_amt*variability))
                rows.append({"TransactionID": txn_id, "Date": d, "Category": cat,
                              "Amount": round(amt,2), "PaymentMode": np.random.choice(payment_modes)})
                txn_id += 1
        elif freq_type == "daily":
            if np.random.random() < 0.6:
                amt = max(20, np.random.normal(base_amt, base_amt*variability))
                rows.append({"TransactionID": txn_id, "Date": d, "Category": cat,
                              "Amount": round(amt,2), "PaymentMode": np.random.choice(payment_modes)})
                txn_id += 1
        elif freq_type == "frequent":
            if np.random.random() < 0.45:
                amt = max(10, np.random.normal(base_amt, base_amt*variability))
                rows.append({"TransactionID": txn_id, "Date": d, "Category": cat,
                              "Amount": round(amt,2), "PaymentMode": np.random.choice(payment_modes)})
                txn_id += 1
        elif freq_type == "occasional":
            prob = 0.12
            if d.month in [11,12]:
                prob = 0.25  # holiday shopping spike
            if np.random.random() < prob:
                amt = max(50, np.random.normal(base_amt, base_amt*variability))
                rows.append({"TransactionID": txn_id, "Date": d, "Category": cat,
                              "Amount": round(amt,2), "PaymentMode": np.random.choice(payment_modes)})
                txn_id += 1

df = pd.DataFrame(rows)
df = df.sort_values("Date").reset_index(drop=True)
df.to_csv("data/expense_data.csv", index=False)
print(df.shape)
print(df.head(10))
