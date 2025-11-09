import streamlit as st
import pandas as pd
import sqlite3
from datetime import datetime

# ---------------- DATABASE SETUP ----------------
conn = sqlite3.connect('expenses.db')
c = conn.cursor()
c.execute('''CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT,
                category TEXT,
                description TEXT,
                amount REAL
            )''')
conn.commit()

# ---------------- STREAMLIT UI ----------------
st.set_page_config(page_title="Expense Tracker", layout="wide")
st.title("Personal & Small Business Expense Tracker")
st.write("Keep tabs on your spending, stay organized, and get a clear snapshot of your financial habits.")

# Sidebar navigation
menu = ["Add Expense", "View Expenses", "Reports"]
choice = st.sidebar.radio("Go to", menu)

# ---------------- ADD EXPENSE PAGE ----------------
if choice == "Add Expense":
    st.subheader("Add a New Expense")
    st.write("Enter your daily expenses to track where your money’s going.")

    date = st.date_input("Date", datetime.today())
    category = st.selectbox("Category", ["Food", "Transport", "Rent", "Utilities", "Supplies", "Entertainment", "Other"])
    description = st.text_input("Description", placeholder="e.g. Coffee with friends or Uber to work")
    amount = st.number_input("Amount ($)", min_value=0.0, step=0.01)

    if st.button("Save Expense"):
        c.execute('INSERT INTO expenses (date, category, description, amount) VALUES (?, ?, ?, ?)',
                  (date.strftime('%Y-%m-%d'), category, description, amount))
        conn.commit()
        st.success(f"Added {category} expense of ${amount:.2f} for {date.strftime('%b %d, %Y')}")

# ---------------- VIEW EXPENSES PAGE ----------------
elif choice == "View Expenses":
    st.subheader("All Your Expenses")
    df = pd.read_sql("SELECT * FROM expenses", conn)

    if not df.empty:
        st.dataframe(df, use_container_width=True)

        delete_id = st.number_input("Enter the ID of an expense to delete", min_value=0, step=1)
        if st.button("Delete Selected Expense"):
            c.execute('DELETE FROM expenses WHERE id=?', (delete_id,))
            conn.commit()
            st.warning(f"Deleted expense ID {delete_id}.")
    else:
        st.info("You haven’t added any expenses yet — start by logging one!")

# ---------------- REPORTS PAGE ----------------
elif choice == "Reports":
    st.subheader("Spending Overview & Insights")
    df = pd.read_sql("SELECT * FROM expenses", conn)

    if not df.empty:
        df['date'] = pd.to_datetime(df['date'])
        df['month'] = df['date'].dt.to_period('M')

        total_spent = df['amount'].sum()
        st.metric("Total Spent", f"${total_spent:,.2f}")

        st.write("### Breakdown by Category")
        cat_summary = df.groupby('category')['amount'].sum().sort_values(ascending=False)
        st.bar_chart(cat_summary)

        st.write("### Monthly Spending Trend")
        month_summary = df.groupby('month')['amount'].sum()
        st.line_chart(month_summary)

        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button(label="Download CSV Report", data=csv, file_name="expense_report.csv", mime="text/csv")

        st.write("Use these reports to identify spending habits and make better financial decisions.")

    else:
        st.info("No expense data yet — add some entries to see your reports here!")

# ---------------- CLOSE CONNECTION ----------------
conn.close()
