"""ShopSmart Sales Dashboard - E-Commerce Analytics Platform."""

from pathlib import Path

import pandas as pd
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

    st.success(f"Loaded {len(df):,} transactions")


if __name__ == "__main__":
    main()
