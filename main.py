import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# ---------------------------
# 1. CREATE SYNTHETIC DATA
# ---------------------------
np.random.seed(42)

dates = pd.date_range(start="2024-01-01", periods=100)

categories = ["Food", "Rent", "Travel", "Shopping", "Bills"]
payment_methods = ["Cash", "UPI", "Card"]

data = pd.DataFrame({
    "Date": np.random.choice(dates, 200),
    "Category": np.random.choice(categories, 200),
    "Amount": np.random.randint(100, 5000, 200),
    "Payment_Method": np.random.choice(payment_methods, 200)
})

data.to_csv("data/expenses.csv", index=False)

# ---------------------------
# 2. LOAD DATA
# ---------------------------
df = pd.read_csv("data/expenses.csv")

# ---------------------------
# 3. CLEANING
# ---------------------------
df["Date"] = pd.to_datetime(df["Date"])

# ---------------------------
# 4. FEATURE ENGINEERING
# ---------------------------
df["Month"] = df["Date"].dt.month
df["Day"] = df["Date"].dt.day

# ---------------------------
# 5. ANALYSIS
# ---------------------------

# Category-wise spending
category_spending = df.groupby("Category")["Amount"].sum()

# Monthly spending
monthly_spending = df.groupby("Month")["Amount"].sum()

print("\nCategory Spending:\n", category_spending)
print("\nMonthly Spending:\n", monthly_spending)

# ---------------------------
# 6. VISUALIZATION
# ---------------------------

# Bar Chart
plt.figure()
category_spending.plot(kind="bar", title="Category-wise Spending")
plt.savefig("images/category_bar.png")

# Pie Chart
plt.figure()
category_spending.plot(kind="pie", autopct="%1.1f%%")
plt.title("Spending Distribution")
plt.savefig("images/pie_chart.png")

# Line Chart
plt.figure()
monthly_spending.plot(kind="line", marker="o")
plt.title("Monthly Spending Trend")
plt.savefig("images/monthly_trend.png")

plt.show()

# ---------------------------
# 7. INSIGHTS
# ---------------------------
max_category = category_spending.idxmax()
print(f"\nHighest spending category: {max_category}")