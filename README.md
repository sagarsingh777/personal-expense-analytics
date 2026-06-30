# Personal Expense Analytics

A data analytics project analyzing a full year of personal financial transactions to understand spending patterns, category breakdowns, and saving behavior.

## Project Overview

This project analyzes 747 personal transactions across 2024 to answer:

- Which expense categories take up the largest share of spending?
- How does total spending trend month over month?
- What payment modes are used most often?
- How much of spending is essential/savings vs. discretionary?
- Which categories spike during certain months (e.g. holiday season)?

## Tech Stack

- Python 3
- pandas, numpy — data processing
- matplotlib, seaborn — visualization
- Jupyter Notebook

## Project Structure

```
personal-expense-analytics/
├── data/
│   └── expense_data.csv              # Sample transaction-level expense dataset (747 records)
├── notebooks/
│   └── personal_expense_analysis.ipynb   # Full analysis with code, charts & insights
├── charts/
│   ├── 01_spending_by_category.png
│   ├── 02_category_share.png
│   ├── 03_monthly_spending_trend.png
│   ├── 04_payment_mode_breakdown.png
│   ├── 05_essential_vs_discretionary.png
│   └── 06_category_month_heatmap.png
├── generate_data.py                   # Script to generate the sample dataset
├── analyze.py                         # Standalone script to run full analysis & export charts
└── README.md
```

## How to Run

```bash
pip install pandas numpy matplotlib seaborn jupyter

# (optional) regenerate the sample dataset
python generate_data.py

# run the full analysis and export charts
python analyze.py

# or explore interactively
jupyter notebook notebooks/personal_expense_analysis.ipynb
```

## Key Insights

- Total spending for 2024 was approximately **$610,000** across 747 transactions.
- **Rent** is by far the largest fixed expense, followed by **Savings/Investment** and **Groceries**.
- About **72% of spending** goes to essential needs and savings, with the remaining **28%** discretionary (dining, entertainment, shopping).
- **Entertainment** and **Shopping** spend noticeably increase in **November**, likely tied to holiday season activity.
- **UPI** and **Credit Card** are the most frequently used payment modes.

## Sample Visualization

![Spending Heatmap](charts/06_category_month_heatmap.png)

---
*Project 4 of 4 — CodTech Data Analytics Internship*
