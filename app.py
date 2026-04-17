import streamlit as st
import pandas as pd
import numpy as np

# Page configuration
st.set_page_config(page_title="ACC102 Stock Analyzer", layout="wide")

# App title
st.title("ACC102 Interactive Stock Analysis Tool")
st.markdown("A simple tool to visualize simulated stock price trends and monthly returns.")

# Sidebar inputs
st.sidebar.header("Settings")
ticker = st.sidebar.text_input("Stock Ticker", value="AAPL")
start_year = st.sidebar.slider("Start Year", 2015, 2025, 2020)

# Function to generate data
def generate_data(ticker, start_year):
    dates = pd.date_range(start=f"{start_year}-01-01", end="2025-12-31", freq="ME")
    initial_price = 100
    changes = np.random.normal(loc=0.005, scale=0.04, size=len(dates))
    prices = initial_price + np.cumsum(changes * initial_price)
    returns = np.random.normal(loc=0.008, scale=0.06, size=len(dates))
    
    df = pd.DataFrame({
        "date": dates,
        "price": prices.round(2),
        "monthly_return": returns.round(4)
    })
    df["ticker"] = ticker
    return df

# Run analysis
if st.sidebar.button("Run Analysis", type="primary"):
    with st.spinner("Generating data..."):
        df = generate_data(ticker, start_year)
        st.success(f"Loaded data for {ticker} from {start_year} to 2025")

        # Display data preview
        st.subheader("Data Preview")
        st.dataframe(df.head(10), use_container_width=True)

        # Plot price trend
        st.subheader("Price Trend")
        st.line_chart(df, x="date", y="price")

        # Plot monthly returns
        st.subheader("Monthly Returns")
        st.line_chart(df, x="date", y="monthly_return")

        # Display key statistics
        st.subheader("Key Statistics")
        st.dataframe(df[["price", "monthly_return"]].describe(), use_container_width=True)

st.markdown("---")
st.caption("For ACC102 Assignment - Simulated data for educational purposes only.")