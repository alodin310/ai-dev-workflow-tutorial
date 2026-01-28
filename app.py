"""ShopSmart Sales Dashboard - E-Commerce Analytics Platform."""

from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

# Constants
DATA_PATH = Path("data/sales-data.csv")
REQUIRED_COLUMNS = ["date", "order_id", "category", "region", "total_amount"]


@st.cache_data
def load_data() -> pd.DataFrame:
    """Load and validate sales data from CSV file."""
    if not DATA_PATH.exists():
        st.error(f"Data file not found: {DATA_PATH}")
        st.stop()

    df = pd.read_csv(DATA_PATH)

    # Validate required columns
    missing_columns = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing_columns:
        st.error(f"Missing required columns: {missing_columns}")
        st.stop()

    # Parse date column
    df["date"] = pd.to_datetime(df["date"])

    return df


def calculate_total_sales(df: pd.DataFrame) -> float:
    """Calculate total sales from all transactions."""
    return df["total_amount"].sum()


def calculate_total_orders(df: pd.DataFrame) -> int:
    """Calculate total number of unique orders."""
    return df["order_id"].nunique()


def format_currency(value: float) -> str:
    """Format value as currency with dollar sign and thousand separators."""
    return f"${value:,.0f}"


def calculate_monthly_sales(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate total sales aggregated by month."""
    monthly = df.groupby(df["date"].dt.to_period("M"))["total_amount"].sum().reset_index()
    monthly.columns = ["month", "sales"]
    monthly["month"] = monthly["month"].dt.to_timestamp()
    return monthly


def calculate_category_sales(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate total sales by product category, sorted descending."""
    category = df.groupby("category")["total_amount"].sum().reset_index()
    category.columns = ["category", "sales"]
    return category.sort_values("sales", ascending=True)


def calculate_region_sales(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate total sales by region, sorted descending."""
    region = df.groupby("region")["total_amount"].sum().reset_index()
    region.columns = ["region", "sales"]
    return region.sort_values("sales", ascending=True)


def main():
    """Main dashboard application."""
    st.set_page_config(
        page_title="ShopSmart Sales Dashboard",
        page_icon="📊",
        layout="wide",
    )

    st.title("📊 ShopSmart Sales Dashboard")

    # Load data
    df = load_data()

    # KPI Section
    total_sales = calculate_total_sales(df)
    total_orders = calculate_total_orders(df)

    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="Total Sales", value=format_currency(total_sales))
    with col2:
        st.metric(label="Total Orders", value=f"{total_orders:,}")

    # Sales Trend Chart
    st.subheader("Sales Trend Over Time")
    monthly_sales = calculate_monthly_sales(df)
    fig_trend = px.line(
        monthly_sales,
        x="month",
        y="sales",
        labels={"month": "Month", "sales": "Sales Amount"},
        template="plotly_white",
        color_discrete_sequence=["#2E86AB"],
    )
    fig_trend.update_traces(hovertemplate="Month: %{x|%b %Y}<br>Sales: $%{y:,.0f}<extra></extra>")
    st.plotly_chart(fig_trend, use_container_width=True)

    # Sales by Category and Region Charts (side by side)
    col_cat, col_reg = st.columns(2)

    with col_cat:
        st.subheader("Sales by Category")
        category_sales = calculate_category_sales(df)
        fig_category = px.bar(
            category_sales,
            x="sales",
            y="category",
            orientation="h",
            labels={"sales": "Sales Amount", "category": "Category"},
            template="plotly_white",
            color_discrete_sequence=["#A23B72"],
        )
        fig_category.update_traces(hovertemplate="Category: %{y}<br>Sales: $%{x:,.0f}<extra></extra>")
        st.plotly_chart(fig_category, use_container_width=True)

    with col_reg:
        st.subheader("Sales by Region")
        region_sales = calculate_region_sales(df)
        fig_region = px.bar(
            region_sales,
            x="sales",
            y="region",
            orientation="h",
            labels={"sales": "Sales Amount", "region": "Region"},
            template="plotly_white",
            color_discrete_sequence=["#F18F01"],
        )
        fig_region.update_traces(hovertemplate="Region: %{y}<br>Sales: $%{x:,.0f}<extra></extra>")
        st.plotly_chart(fig_region, use_container_width=True)


if __name__ == "__main__":
    main()
