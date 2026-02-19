import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set page config
st.set_page_config(page_title="Sales Data Analysis", layout="wide")

# --- Helper Function: Generate Dummy Data ---
@st.cache_data
def load_data():
    # If file exists, load it. If not, generate it.
    try:
        df = pd.read_csv('sales_data.csv')
    except FileNotFoundError:
        # Generate dummy data
        dates = pd.date_range(start='2023-01-01', periods=100)
        regions = ['North', 'South', 'East', 'West']
        products = ['Laptop', 'Headphones', 'Mouse', 'Keyboard', 'Monitor']
        
        data = {
            'Date': np.random.choice(dates, 200),
            'Region': np.random.choice(regions, 200),
            'Product': np.random.choice(products, 200),
            'Sales': np.random.randint(100, 5000, 200),
            'Profit': np.random.randint(10, 1000, 200)
        }
        df = pd.DataFrame(data)
        df.to_csv('sales_data.csv', index=False)
    
    return df

# --- UI Setup ---
st.title("📊 Sales Data Analysis Dashboard")
st.markdown("Analyze trends and generate insights from your sales data.")

# Load Data
df = load_data()

# Sidebar Filters
st.sidebar.header("Filter Data")
selected_region = st.sidebar.multiselect("Select Region", df['Region'].unique(), df['Region'].unique())
selected_product = st.sidebar.multiselect("Select Product", df['Product'].unique(), df['Product'].unique())

# Filter DataFrame
filtered_df = df[(df['Region'].isin(selected_region)) & (df['Product'].isin(selected_product))]

# KPI Metrics
col1, col2, col3 = st.columns(3)
col1.metric("Total Sales", f"${filtered_df['Sales'].sum():,.2f}")
col2.metric("Total Profit", f"${filtered_df['Profit'].sum():,.2f}")
col3.metric("Total Order Count", len(filtered_df))

# Visualizations
st.markdown("### 📈 Visualizations")

row1_col1, row1_col2 = st.columns(2)

# Visualizations
st.markdown("### 📈 Visualizations")

row1_col1, row1_col2 = st.columns(2)

with row1_col1:
    st.markdown("#### Sales by Region")
    fig_region = plt.figure(figsize=(10, 6))
    sns.barplot(data=filtered_df, x='Region', y='Sales', estimator=sum, palette='viridis', errorbar=None)
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    st.pyplot(fig_region)

with row1_col2:
    st.markdown("#### Sales by Product")
    fig_prod = plt.figure(figsize=(10, 6))
    sns.barplot(data=filtered_df, x='Product', y='Sales', estimator=sum, palette='magma', errorbar=None)
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    st.pyplot(fig_prod)

st.divider()

st.subheader("📊 Sales Trend Over Time")
# Convert Date to string for display or datetime for plotting if needed
filtered_df['Date'] = pd.to_datetime(filtered_df['Date'])
trend_df = filtered_df.groupby('Date')['Sales'].sum().reset_index()

fig_trend = plt.figure(figsize=(12, 5))
sns.lineplot(data=trend_df, x='Date', y='Sales', color="#4ADE80", linewidth=2.5)
plt.fill_between(trend_df['Date'], trend_df['Sales'], color="#4ADE80", alpha=0.1)
plt.title("Daily Sales Trend")
plt.xticks(rotation=45)
st.pyplot(fig_trend)


# AI Insights Section
st.divider()
st.subheader("🤖 AI-Powered Business Insights")
best_product = filtered_df.groupby('Product')['Sales'].sum().idxmax()
best_region = filtered_df.groupby('Region')['Sales'].sum().idxmax()
total_rev = filtered_df['Sales'].sum()

st.info(f"""
**Key Findings:**
- The top-performing product is **{best_product}**, driving significant revenue.
- **{best_region}** region is leading in sales volume.
- Strategy Recommendation: Focus marketing efforts on **{best_product}** in the **{best_region}** region to maximize ROI.
""")

# Data Table
st.subheader("📄 Raw Data Export")
st.dataframe(filtered_df)

st.markdown("---")
st.caption("Sales Analytics Dashboard v2.0 | Designed by Sijo Mathew")
