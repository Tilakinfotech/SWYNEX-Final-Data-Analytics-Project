
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Amazon Sales Analytics",
    page_icon="📊",
    layout="wide"
)

@st.cache_data
def load_data():
    df = pd.read_csv("Amazon_Sales_Cleaned.csv", low_memory=False)
    df.columns = df.columns.str.strip()
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce")
    df["Qty"] = pd.to_numeric(df["Qty"], errors="coerce").fillna(0)
    return df

df = load_data()

st.title("📊 Amazon Sales Analytics Dashboard")
st.caption("SWYNEX Technologies | Data Analytics Case Study")

# Sidebar filters
st.sidebar.header("Dashboard Filters")

categories = sorted(df["Category"].dropna().unique())
selected_categories = st.sidebar.multiselect(
    "Select Category",
    categories,
    default=categories
)

states = sorted(df["ship-state"].dropna().unique())
selected_states = st.sidebar.multiselect(
    "Select State",
    states,
    default=states
)

statuses = sorted(df["Status"].dropna().unique())
selected_statuses = st.sidebar.multiselect(
    "Select Order Status",
    statuses,
    default=statuses
)

valid_dates = df["Date"].dropna()
start_date, end_date = st.sidebar.date_input(
    "Select Date Range",
    value=(valid_dates.min().date(), valid_dates.max().date())
)

filtered = df[
    (df["Category"].isin(selected_categories)) &
    (df["ship-state"].isin(selected_states)) &
    (df["Status"].isin(selected_statuses)) &
    (df["Date"].dt.date >= start_date) &
    (df["Date"].dt.date <= end_date)
].copy()

# KPI calculations
sales = filtered["Amount"].sum()
orders = filtered["Order ID"].nunique()
quantity = filtered["Qty"].sum()
aov = sales / orders if orders else 0

st.markdown("### Business Performance")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Sales", f"₹{sales:,.0f}")
c2.metric("Total Orders", f"{orders:,}")
c3.metric("Total Quantity", f"{quantity:,.0f}")
c4.metric("Average Order Value", f"₹{aov:,.2f}")

st.divider()

if filtered.empty:
    st.warning("No records found. Please change the filters.")
else:
    # Monthly sales
    st.subheader("Monthly Sales Trend")
    monthly = (
        filtered.dropna(subset=["Date"])
        .groupby(filtered.dropna(subset=["Date"])["Date"].dt.to_period("M"))["Amount"]
        .sum().reset_index()
    )
    monthly["Month"] = monthly["Date"].astype(str)

    fig1 = px.line(
        monthly, x="Month", y="Amount",
        markers=True, title="Monthly Revenue"
    )
    st.plotly_chart(fig1, use_container_width=True)

    left, right = st.columns(2)

    # Category sales
    with left:
        st.subheader("Category-wise Sales")
        category = (
            filtered.groupby("Category")["Amount"]
            .sum().sort_values(ascending=False).reset_index()
        )
        fig2 = px.bar(
            category, x="Category", y="Amount",
            title="Sales by Category", color="Category"
        )
        st.plotly_chart(fig2, use_container_width=True)

    # Order status
    with right:
        st.subheader("Order Status Distribution")
        status = filtered["Status"].value_counts().reset_index()
        status.columns = ["Status", "Orders"]
        fig3 = px.pie(
            status, names="Status", values="Orders",
            title="Orders by Status"
        )
        st.plotly_chart(fig3, use_container_width=True)

    left, right = st.columns(2)

    # State sales
    with left:
        st.subheader("Top 10 States")
        state = (
            filtered.groupby("ship-state")["Amount"]
            .sum().nlargest(10).reset_index()
        )
        fig4 = px.bar(
            state, x="Amount", y="ship-state",
            orientation="h", title="Top States by Sales"
        )
        st.plotly_chart(fig4, use_container_width=True)

    # Top products
    with right:
        st.subheader("Top 10 Products")
        products = (
            filtered.groupby("SKU")["Amount"]
            .sum().nlargest(10).reset_index()
        )
        fig5 = px.bar(
            products, x="Amount", y="SKU",
            orientation="h", title="Top Products by Sales"
        )
        st.plotly_chart(fig5, use_container_width=True)

    st.subheader("Filtered Sales Data")
    st.dataframe(filtered.head(500), use_container_width=True)

    csv = filtered.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download Filtered Data",
        data=csv,
        file_name="Amazon_Sales_Filtered.csv",
        mime="text/csv"
    )

st.caption("Developed as part of the SWYNEX Data Analytics Case Study.")
