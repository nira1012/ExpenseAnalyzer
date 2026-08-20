import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LinearRegression
import numpy as np

# --- Page Setup ---
st.set_page_config(page_title="💸 Smart Expense Calculator", page_icon="💰", layout="wide")

st.title("💰 Smart Salary & Expense Calculator")
st.markdown("### _Instantly analyze your expenses, predict savings, and get personalized financial tips!_")

st.sidebar.header("🧾 Enter Your Monthly Details")

# --- User Inputs ---
name = st.sidebar.text_input("👤 Enter Your Name")
salary = st.sidebar.number_input("💼 Monthly Salary (₹)", min_value=0, step=1000)
rent = st.sidebar.number_input("🏠 Rent (₹)", min_value=0, step=500)
food = st.sidebar.number_input("🍴 Food & Groceries (₹)", min_value=0, step=500)
transport = st.sidebar.number_input("🚗 Transport (₹)", min_value=0, step=500)
shopping = st.sidebar.number_input("🛍️ Shopping (₹)", min_value=0, step=500)
other = st.sidebar.number_input("📦 Other Expenses (₹)", min_value=0, step=500)

# --- Compute when button pressed ---
if st.sidebar.button("✨ Analyze My Expenses"):
    if salary <= 0:
        st.warning("⚠️ Please enter a valid salary amount!")
    else:
        # Calculate savings
        total_exp = rent + food + transport + shopping + other
        savings = salary - total_exp

        # Prepare data
        df = pd.DataFrame({
            "Category": ["Rent", "Food", "Transport", "Shopping", "Other"],
            "Amount": [rent, food, transport, shopping, other]
        })

        # Expense Tips Logic
        top_exp_cat = df.loc[df["Amount"].idxmax(), "Category"]
        exp_ratio = (df["Amount"].max() / salary) * 100
        if exp_ratio > 35:
            tip = f"⚠️ You’re spending too much on **{top_exp_cat} ({exp_ratio:.1f}% of your salary)**. Try reducing it!"
        elif exp_ratio > 20:
            tip = f"🟡 Moderate spending on **{top_exp_cat}**. You could save more by cutting small costs."
        else:
            tip = f"🟢 Excellent spending balance! You manage your **{top_exp_cat}** expenses well."

        # --- Display Results ---
        st.success(f"### 💵 {name if name else 'User'}’s Expense Summary")
        st.markdown(f"**Total Salary:** ₹{salary:,.0f}  \n"
                    f"**Total Expenses:** ₹{total_exp:,.0f}  \n"
                    f"**Monthly Savings:** ₹{savings:,.0f}")

        st.info(tip)

        # --- Charts Layout ---
        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### 📊 Expense Breakdown")
            fig1, ax1 = plt.subplots()
            sns.barplot(data=df, x="Category", y="Amount", palette="coolwarm", ax=ax1)
            plt.xticks(rotation=45)
            st.pyplot(fig1)

        with col2:
            st.markdown("### 🥧 Expense Distribution")
            fig2, ax2 = plt.subplots()
            ax2.pie(df["Amount"], labels=df["Category"], autopct="%1.1f%%", startangle=90)
            st.pyplot(fig2)

        # --- Future Savings Forecast ---
        st.markdown("### 📈 6-Month Savings Forecast")
        months = np.arange(1, 7)
        forecast = [savings * (1.05 ** i) for i in range(6)]
        fig3, ax3 = plt.subplots()
        ax3.plot(months, forecast, marker="o", color="green")
        ax3.set_xlabel("Month")
        ax3.set_ylabel("Projected Savings (₹)")
        ax3.set_title("Predicted 6-Month Growth in Savings")
        st.pyplot(fig3)

        # --- Summary Message ---
        if savings > 0:
            st.success(f"🎯 Great job, {name if name else 'User'}! You’re saving **₹{savings:,.0f}** every month. Keep it up!")
        else:
            st.error(f"💸 Uh oh! You’re overspending by ₹{abs(savings):,.0f}. Try adjusting your expenses.")

else:
    st.info("👈 Enter your salary and expenses on the sidebar, then click **Analyze My Expenses** to get your personalized insights.")

# --- Footer ---
st.markdown("---")
st.caption("© 2025 Smart Expense Calculator | Built with ❤️ by Niranjana using Streamlit & Python")
