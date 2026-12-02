import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Superstore Executive Dashboard", page_icon="📊", layout="wide")


@st.cache_data
def load_data():
    df = pd.read_csv("data/train.csv")
    df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True)
    df["Ship Date"] = pd.to_datetime(df["Ship Date"], dayfirst=True)
    df["Ship Days"] = (df["Ship Date"] - df["Order Date"]).dt.days
    df["Year"] = df["Order Date"].dt.year
    df["Month"] = df["Order Date"].dt.to_period("M").dt.to_timestamp()
    return df


df = load_data()

st.title("📊 Superstore Executive BI Dashboard")
st.caption("Interactive sales analysis: filter, explore, and download.")

# ---------------- Sidebar filters ----------------
st.sidebar.header("🔎 Filters")

years = sorted(df["Year"].unique())
sel_years = st.sidebar.multiselect("Year", years, default=years)

regions = sorted(df["Region"].unique())
sel_regions = st.sidebar.multiselect("Region", regions, default=regions)

categories = sorted(df["Category"].unique())
sel_cats = st.sidebar.multiselect("Category", categories, default=categories)

segments = sorted(df["Segment"].unique())
sel_segs = st.sidebar.multiselect("Segment", segments, default=segments)

filtered = df[
    df["Year"].isin(sel_years)
    & df["Region"].isin(sel_regions)
    & df["Category"].isin(sel_cats)
    & df["Segment"].isin(sel_segs)
]

# ---------------- Empty-state handling ----------------
if filtered.empty:
    st.warning("⚠️ No data matches the selected filters. Please widen your selection.")
    st.stop()

# ---------------- KPI cards ----------------
total_sales = filtered["Sales"].sum()
orders = filtered["Order ID"].nunique()
aov = total_sales / orders
customers = filtered["Customer ID"].nunique()
avg_ship = filtered["Ship Days"].mean()

# delta vs. the full dataset average order value
overall_aov = df["Sales"].sum() / df["Order ID"].nunique()

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Total Sales", f"${total_sales:,.0f}")
c2.metric("Orders", f"{orders:,}")
c3.metric("Avg Order Value", f"${aov:,.0f}", f"{(aov - overall_aov) / overall_aov:+.1%} vs overall")
c4.metric("Customers", f"{customers:,}")
c5.metric("Avg Ship Days", f"{avg_ship:.1f}", help="Lower is better")

st.divider()

# ---------------- Visuals ----------------
left, right = st.columns(2)

# 1) Trend
monthly = filtered.groupby("Month", as_index=False)["Sales"].sum()
fig_trend = px.line(monthly, x="Month", y="Sales", markers=True, title="Monthly Sales Trend")
left.plotly_chart(fig_trend, use_container_width=True)

# 2) Comparison
sub = (
    filtered.groupby("Sub-Category", as_index=False)["Sales"].sum().sort_values("Sales")
)
fig_bar = px.bar(
    sub, x="Sales", y="Sub-Category", orientation="h", title="Sales by Sub-Category"
)
right.plotly_chart(fig_bar, use_container_width=True)

# 3) Drilldown (Treemap: Category > Sub-Category > Region)
fig_tree = px.treemap(
    filtered,
    path=["Category", "Sub-Category", "Region"],
    values="Sales",
    title="Drilldown: Category → Sub-Category → Region",
)
st.plotly_chart(fig_tree, use_container_width=True)

# 4) Relationship: Ship Mode vs ship days
col_a, col_b = st.columns(2)
mode = filtered.groupby("Ship Mode", as_index=False).agg(
    Sales=("Sales", "sum"), AvgShipDays=("Ship Days", "mean")
)
fig_mode = px.scatter(
    mode, x="AvgShipDays", y="Sales", size="Sales", color="Ship Mode",
    title="Ship Mode: Speed vs Sales",
)
col_a.plotly_chart(fig_mode, use_container_width=True)

top_states = (
    filtered.groupby("State", as_index=False)["Sales"].sum().nlargest(10, "Sales")
)
fig_state = px.bar(top_states, x="State", y="Sales", title="Top 10 States by Sales")
col_b.plotly_chart(fig_state, use_container_width=True)

# ---------------- Automated insight ----------------
top_region = filtered.groupby("Region")["Sales"].sum().idxmax()
top_cat = filtered.groupby("Category")["Sales"].sum().idxmax()
top_cat_share = filtered.groupby("Category")["Sales"].sum().max() / total_sales
best_month = monthly.loc[monthly["Sales"].idxmax(), "Month"].strftime("%B %Y")

st.info(
    f"💡 **Insight:** Within the current selection, **{top_region}** is the strongest region, "
    f"**{top_cat}** leads categories with **{top_cat_share:.0%}** of sales, "
    f"and the peak month was **{best_month}**."
)

# ---------------- Download ----------------
st.download_button(
    "⬇️ Download filtered data (CSV)",
    data=filtered.to_csv(index=False).encode("utf-8"),
    file_name="filtered_superstore.csv",
    mime="text/csv",
)