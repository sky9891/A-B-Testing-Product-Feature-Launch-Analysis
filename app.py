import streamlit as st
import pandas as pd
import plotly.express as px
import os
# Import our custom logic from the src folder
from src.stats_utils import calculate_p_value 

st.set_page_config(page_title="Tier-1 A/B Testing Dashboard", layout="wide")
st.title("📊 Product Feature Launch A/B Test Results")

DATA_FILE = 'data/ab_results.csv'
if not os.path.exists(DATA_FILE):
    st.error(f"Data file not found. Please run 'python src/data_gen.py' in your terminal first.")
    st.stop()

df = pd.read_csv(DATA_FILE)

# --- Analysis & Display ---
results = df.groupby('group')['converted'].agg(['sum', 'count'])
conv_a, conv_b = results.loc['control', 'sum'], results.loc['treatment', 'sum']
n_a, n_b = results.loc['control', 'count'], results.loc['treatment', 'count']

# Use the cleaner utility function
p_val = calculate_p_value(df)

col1, col2, col3 = st.columns(3)
col1.metric("Control CR", f"{(conv_a/n_a):.2%}")
col2.metric("Treatment CR", f"{(conv_b/n_b):.2%}")
col3.metric("P-Value", f"{p_val:.4f}")

fig = px.bar(results.reset_index(), x='group', y='sum', title="Conversions")
st.plotly_chart(fig)

if p_val < 0.05:
    st.success("✅ Significant Result: Deploy Feature!")
else:
    st.error("❌ Insignificant Result: Do Not Deploy.")
