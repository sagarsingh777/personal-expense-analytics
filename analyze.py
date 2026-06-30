import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")
plt.rcParams["figure.dpi"] = 110

df = pd.read_csv("data/expense_data.csv", parse_dates=["Date"])
df["Month"] = df["Date"].dt.to_period("M").astype(str)

# 1. Spending by category
cat_spend = df.groupby("Category")["Amount"].sum().sort_values(ascending=False)
plt.figure(figsize=(9,5))
sns.barplot(x=cat_spend.values, y=cat_spend.index, hue=cat_spend.index, palette="viridis", legend=False)
plt.title("Total Spending by Category (2024)")
plt.xlabel("Total Amount ($)")
plt.tight_layout()
plt.savefig("charts/01_spending_by_category.png")
plt.close()

# 2. Category share (pie)
plt.figure(figsize=(8,8))
plt.pie(cat_spend.values, labels=cat_spend.index, autopct="%1.1f%%",
        colors=sns.color_palette("Set3"), startangle=90)
plt.title("Expense Category Share")
plt.tight_layout()
plt.savefig("charts/02_category_share.png")
plt.close()

# 3. Monthly spending trend
monthly = df.groupby("Month")["Amount"].sum().reset_index()
plt.figure(figsize=(12,5))
plt.plot(monthly["Month"], monthly["Amount"], marker="o", color="#4F46E5")
plt.xticks(rotation=45, ha="right")
plt.title("Monthly Total Spending")
plt.ylabel("Amount ($)")
plt.tight_layout()
plt.savefig("charts/03_monthly_spending_trend.png")
plt.close()

# 4. Payment mode breakdown
pay_counts = df["PaymentMode"].value_counts()
plt.figure(figsize=(7,5))
sns.barplot(x=pay_counts.index, y=pay_counts.values, hue=pay_counts.index, palette="mako", legend=False)
plt.title("Transactions by Payment Mode")
plt.ylabel("Number of Transactions")
plt.tight_layout()
plt.savefig("charts/04_payment_mode_breakdown.png")
plt.close()

# 5. Essential vs Discretionary spending
essential = ["Rent", "Groceries", "Utilities", "Transport", "Healthcare", "Savings/Investment"]
df["SpendType"] = df["Category"].apply(lambda c: "Essential/Savings" if c in essential else "Discretionary")
type_spend = df.groupby("SpendType")["Amount"].sum()
plt.figure(figsize=(6,6))
plt.pie(type_spend.values, labels=type_spend.index, autopct="%1.1f%%",
        colors=["#10B981", "#F59E0B"], startangle=90)
plt.title("Essential/Savings vs Discretionary Spending")
plt.tight_layout()
plt.savefig("charts/05_essential_vs_discretionary.png")
plt.close()

# 6. Category spend by month (heatmap)
pivot = df.pivot_table(index="Category", columns="Month", values="Amount", aggfunc="sum", fill_value=0)
plt.figure(figsize=(13,7))
sns.heatmap(pivot, cmap="YlOrRd", annot=False)
plt.title("Spending Heatmap: Category vs Month")
plt.tight_layout()
plt.savefig("charts/06_category_month_heatmap.png")
plt.close()

print("Charts generated.")
print("\n--- Summary Stats ---")
print(f"Total Transactions: {len(df):,}")
print(f"Total Spending (2024): ${df['Amount'].sum():,.2f}")
print(f"Avg Monthly Spend: ${monthly['Amount'].mean():,.2f}")
print(f"Top Category: {cat_spend.index[0]} (${cat_spend.iloc[0]:,.2f})")
print(f"Essential/Savings vs Discretionary: {dict(type_spend.round(2))}")
