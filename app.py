
import streamlit as st
import pandas as pd
import plotly.express as px

from financial_analyzer import FinancialAnalyzer


# PAGE CONFIGURATION
st.set_page_config(
    page_title="Financial Statement Analyzer",
    page_icon="📊",
    layout="wide"
)

st.title("📊 AI-Powered Financial Statement Analyzer")

st.write(
    "Analyze financial performance, profitability "
    "and business trends using Python."
)

st.divider()


# FILE UPLOAD
st.subheader("Upload Financial Statement")

uploaded_file = st.file_uploader(
    "Upload your financial data",
    type=["csv", "xlsx", "xls"]
)

if uploaded_file is not None:
    analyzer = FinancialAnalyzer(uploaded_file)
else:
    analyzer = FinancialAnalyzer(
        "data/financial_data.csv"
    )


# LOAD AND ANALYZE DATA
try:
    data = analyzer.load_data()
    data = analyzer.calculate_metrics()
    summary = analyzer.get_summary()

except Exception as e:
    st.error(f"Unable to analyze financial data: {e}")
    st.info(
        "Check that your file contains the required "
        "financial columns and valid numeric values."
    )
    st.stop()


# FINANCIAL OVERVIEW
st.subheader("Financial Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Revenue",
    f"₹{summary['Total Revenue']:,.0f}"
)

col2.metric(
    "Total Expenses",
    f"₹{summary['Total Expenses']:,.0f}"
)

col3.metric(
    "Net Profit",
    f"₹{summary['Total Net Profit']:,.0f}"
)

col4.metric(
    "Overall Net Profit Margin",
    f"{summary['Overall Net Profit Margin']:.2f}%"
)

st.divider()


# PROFITABILITY METRICS
st.subheader("Profitability Analysis")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Gross Profit Margin",
    f"{data['Gross_Profit_Margin'].mean():.2f}%"
)

col2.metric(
    "Operating Profit Margin",
    f"{data['Operating_Profit_Margin'].mean():.2f}%"
)

col3.metric(
    "Average Expense Ratio",
    f"{data['Expense_Ratio'].mean():.2f}%"
)

st.divider()


# REVENUE VS NET PROFIT
st.subheader("Revenue vs Net Profit")

fig1 = px.bar(
    data,
    x="Month",
    y=["Revenue", "Net_Profit"],
    barmode="group",
    title="Monthly Revenue and Net Profit"
)

st.plotly_chart(fig1, use_container_width=True)


# MONTHLY PROFIT TREND
st.subheader("Monthly Profit Trend")

fig2 = px.line(
    data,
    x="Month",
    y="Net_Profit",
    markers=True,
    title="Net Profit Throughout the Year"
)

st.plotly_chart(fig2, use_container_width=True)


# REVENUE GROWTH
st.subheader("Monthly Revenue Growth")

fig3 = px.bar(
    data,
    x="Month",
    y="Revenue_Growth",
    title="Month-over-Month Revenue Growth (%)",
    labels={"Revenue_Growth": "Revenue Growth (%)"}
)

st.plotly_chart(fig3, use_container_width=True)


# EXPENSE BREAKDOWN
st.subheader("Expense Breakdown")

expense_data = pd.DataFrame({
    "Expense": [
        "Cost of Goods Sold",
        "Operating Expenses",
        "Interest Expense",
        "Tax Expense"
    ],
    "Amount": [
        data["Cost_of_Goods_Sold"].sum(),
        data["Operating_Expenses"].sum(),
        data["Interest_Expense"].sum(),
        data["Tax_Expense"].sum()
    ]
})

fig4 = px.pie(
    expense_data,
    names="Expense",
    values="Amount",
    title="Distribution of Total Expenses"
)

st.plotly_chart(fig4, use_container_width=True)


# BEST PERFORMING MONTH
month, profit = analyzer.best_performing_month()

st.success(
    f"Best Performing Month: {month} "
    f"with a net profit of ₹{profit:,.0f}"
)


# DETAILED FINANCIAL DATA
st.subheader("Detailed Financial Analysis")

st.dataframe(data, use_container_width=True)


# DOWNLOAD REPORT
csv = data.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Financial Report",
    data=csv,
    file_name="financial_analysis_report.csv",
    mime="text/csv"
)


# FOOTER
st.divider()

st.caption(
    "Financial Statement Analyzer | "
    "Built with Python, Pandas, Plotly and Streamlit"
)
