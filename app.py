import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(page_title="Advanced Expense Tracker", layout="wide")

st.title("💰 Advanced Expense Tracker Dashboard")

# -----------------------------
# LOAD DATA
# -----------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("data/expenses.csv")
    df["Date"] = pd.to_datetime(df["Date"])
    df["Month"] = df["Date"].dt.month
    return df

df = load_data()

# -----------------------------
# SIDEBAR
# -----------------------------
st.sidebar.header("⚙️ Settings")

categories = df["Category"].unique()

selected_category = st.sidebar.multiselect(
    "Select Category",
    categories,
    default=categories
)

# Budget input
budget = st.sidebar.number_input("💵 Set Monthly Budget", min_value=1000, value=20000)

filtered_df = df[df["Category"].isin(selected_category)]

# -----------------------------
# KPIs
# -----------------------------
total_spent = filtered_df["Amount"].sum()
avg_spent = filtered_df["Amount"].mean()

col1, col2 = st.columns(2)
col1.metric("Total Spending", f"₹{total_spent}")
col2.metric("Average Spending", f"₹{round(avg_spent,2)}")

# -----------------------------
# BUDGET ALERT
# -----------------------------
st.subheader("🚨 Budget Status")

if total_spent > budget:
    st.error("❌ Budget Exceeded!")
else:
    st.success("✅ Within Budget")

# -----------------------------
# CATEGORY ANALYSIS
# -----------------------------
st.subheader("📊 Category Spending")

category_spending = filtered_df.groupby("Category")["Amount"].sum()

fig1, ax1 = plt.subplots()
category_spending.plot(kind="bar", ax=ax1)
st.pyplot(fig1)

# -----------------------------
# CATEGORY BUDGET COMPARISON
# -----------------------------
st.subheader("📊 Budget vs Spending")

category_budget = {cat: budget/len(categories) for cat in categories}

comparison_df = pd.DataFrame({
    "Spending": category_spending,
    "Budget": [category_budget.get(cat, 0) for cat in category_spending.index]
})

fig2, ax2 = plt.subplots()
comparison_df.plot(kind="bar", ax=ax2)
st.pyplot(fig2)

# -----------------------------
# MONTHLY TREND
# -----------------------------
st.subheader("📈 Monthly Trend")

monthly_spending = filtered_df.groupby("Month")["Amount"].sum()

fig3, ax3 = plt.subplots()
monthly_spending.plot(kind="line", marker="o", ax=ax3)
st.pyplot(fig3)

# -----------------------------
# SMART INSIGHTS
# -----------------------------
st.subheader("🧠 Smart Insights")

top_category = category_spending.idxmax()
st.write(f"👉 You spend most on **{top_category}**")

if total_spent > budget:
    st.warning("⚠️ Reduce spending in high categories")
else:
    st.info("👍 Good financial control")

# -----------------------------
# SIMPLE PREDICTION (BONUS)
# -----------------------------
st.subheader("🔮 Next Month Prediction")

if len(monthly_spending) > 1:
    trend = np.polyfit(monthly_spending.index, monthly_spending.values, 1)
    next_month = len(monthly_spending) + 1
    prediction = trend[0] * next_month + trend[1]

    st.write(f"📌 Predicted next month spending: ₹{int(prediction)}")
else:
    st.write("Not enough data for prediction")