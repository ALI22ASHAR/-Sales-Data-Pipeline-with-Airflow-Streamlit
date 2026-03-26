import streamlit as st
import pandas as pd
import sqlite3
from streamlit_autorefresh import st_autorefresh

st_autorefresh(interval=30000, key="refresh")  # refresh every 30 sec

st.title("📊 Sales Dashboard")

# Load data from SQLite database
@st.cache_data(ttl=30)
def load_data():
    conn = sqlite3.connect('database/sales_data.db')
    df = pd.read_sql_query("SELECT * FROM sales", conn)
    conn.close()
    return df
df = load_data()

st.header("Sales Data Overview")



selected_states = st.sidebar.multiselect(
    "Choose State",
    options=sorted(df["State"].dropna().unique()),
    default=sorted(df["State"].dropna().unique()),
)

state_filtered_df = df[df["State"].isin(selected_states)]

selected_cities = st.sidebar.multiselect(
    "Choose City",
    options=sorted(state_filtered_df["City"].dropna().unique()),
    default=sorted(state_filtered_df["City"].dropna().unique()),
)

city_filtered_df = state_filtered_df[state_filtered_df["City"].isin(selected_cities)]

selected_regions = st.sidebar.multiselect(
    "Choose Region",
    options=sorted(city_filtered_df["Region"].dropna().unique()),
    default=sorted(city_filtered_df["Region"].dropna().unique()),
)

filtered_df = city_filtered_df[city_filtered_df["Region"].isin(selected_regions)]

products_sales = (
    filtered_df.groupby("Product Name", as_index=False)["Sales"]
    .sum()
    .sort_values("Sales", ascending=False)
)

total_sales = filtered_df["Sales"].sum()
st.metric("Total Sales (Selected States)", f"${total_sales:,.2f}")

st.subheader("Products and Sales")
st.dataframe(products_sales, use_container_width=True)

st.subheader("Top 15 Products by Sales")
top_15_products = products_sales.head(15).set_index("Product Name")
st.bar_chart(top_15_products["Sales"])


st.subheader("Annual Sales")
annual_sales = (
    filtered_df.assign(OrderDate=pd.to_datetime(filtered_df["Order Date"], errors="coerce"))
    .dropna(subset=["OrderDate"])
    .assign(Year=lambda x: x["OrderDate"].dt.year)
    .groupby("Year", as_index=False)["Sales"]
    .sum()
    .sort_values("Year")
)
st.bar_chart(annual_sales.set_index("Year")["Sales"])