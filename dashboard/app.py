
import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Nassau Candy Profitability Dashboard",
    page_icon="🍫",
    layout="wide"
)
st.markdown("""
<style>
[data-testid="stHeaderActionElements"] {
    display: none;
}
</style>
""", unsafe_allow_html=True)

# Load analysis data
df = pd.read_csv("data/Nassau_Candy_Cleaned_Analysis.csv")
product_analysis = pd.read_csv("data/Product_Profitability_Analysis.csv")
division_analysis = pd.read_csv("data/Division_Profitability_Analysis.csv")

# Dashboard title
st.title("🍫 Nassau Candy Profitability Dashboard")
st.markdown(
    "### Product Line Profitability & Margin Performance Analysis"
)

st.write(
    "An interactive overview of sales, costs, gross profit "
    "and product profitability."
)


# Product Search
st.sidebar.subheader("Product Search")

search_product = st.sidebar.text_input(
    "Enter Product Name"
)


# Sidebar filters
st.sidebar.header("Dashboard Filters")

selected_division = st.sidebar.selectbox(
    "Select Division",
    ["All"] + sorted(df["Division"].dropna().unique().tolist())
)

if selected_division != "All":
    df = df[df["Division"] == selected_division]
    product_analysis = product_analysis[
        product_analysis["Product Name"].isin(df["Product Name"].unique())
    ]
    division_analysis = division_analysis[
        division_analysis["Division"] == selected_division
    ]


if search_product:
    product_analysis = product_analysis[
        product_analysis["Product Name"].str.contains(
            search_product, case=False, na=False
        )
    ]


# Key performance indicators
total_sales = df["Sales"].sum()
total_cost = df["Cost"].sum()
total_profit = df["Gross Profit"].sum()
total_units = df["Units"].sum()
overall_margin = (total_profit / total_sales) * 100

st.subheader("Business Overview")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Sales", f"{total_sales:,.2f}")
col2.metric("Total Cost", f"{total_cost:,.2f}")
col3.metric("Gross Profit", f"{total_profit:,.2f}")
col4.metric("Gross Margin", f"{overall_margin:.2f}%")
col5.metric("Units Sold", f"{total_units:,.0f}")

# Product profitability table
st.subheader("Top 5 Products by Gross Profit")

st.dataframe(
    product_analysis[
        ["Product Name", "Sales", "Gross Profit", "Gross Margin %"]
    ].head(5),
    use_container_width=True
)

# Division performance table
st.subheader("Division Performance")

st.dataframe(
    division_analysis,
    use_container_width=True
)


# Product Profitability Charts
st.subheader("Product Profitability Analysis")

chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.write("Gross Profit by Product")
    profit_chart = product_analysis.set_index("Product Name")["Gross Profit"]
    st.bar_chart(profit_chart)

with chart_col2:
    st.write("Gross Margin by Product")
    margin_chart = product_analysis.set_index("Product Name")["Gross Margin %"]
    st.bar_chart(margin_chart)


# Monthly Sales and Profit Trends
st.subheader("Monthly Business Trends")

monthly_data = df.copy()

monthly_data["Order Date"] = pd.to_datetime(
    monthly_data["Order Date"],
    format="%Y-%m-%d"

)

monthly_data["Month"] = (
    monthly_data["Order Date"].dt.to_period("M").astype(str)
)

monthly_summary = monthly_data.groupby("Month").agg({
    "Sales": "sum",
    "Gross Profit": "sum"
}).reset_index()

trend_col1, trend_col2 = st.columns(2)

with trend_col1:
    st.write("Monthly Sales Trend")
    st.line_chart(
        monthly_summary.set_index("Month")["Sales"]
    )

with trend_col2:
    st.write("Monthly Gross Profit Trend")
    st.line_chart(
        monthly_summary.set_index("Month")["Gross Profit"]
    )
