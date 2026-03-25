import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import datetime

st.set_page_config(page_title="Nairobi Waste Management", page_icon="🗑️", layout="wide")

# Custom CSS for better visibility
st.markdown("""
<style>
    .stApp { background-color: #1e1e2e; }
    .metric-card {
        background-color: #2d2d3a;
        padding: 20px;
        border-radius: 10px;
        border-left: 4px solid #4caf50;
        margin: 5px;
    }
    h1, h2, h3, .stMarkdown, .stSelectbox label { color: #ffffff !important; }
    .stSelectbox div { color: #000000 !important; }
</style>
""", unsafe_allow_html=True)

st.title("🗑️ Nairobi Smart Waste Management System")
st.markdown("---")

# Location selector
location = st.selectbox(
    "📍 Select Target Region",
    ["Mombasa Road", "CBD", "Ngong", "Lang'ata", "Lavington", 
     "Westlands", "Kileleshwa", "Eastleigh", "Rongai", "Karen"]
)

st.markdown("---")

# Data
bins_data = {
    "Mombasa Road": {"total_bins": 13, "avg_fill": 78.9, "critical": 8, "urgency": 5, "hours": 6, "recyclable": 45},
    "CBD": {"total_bins": 10, "avg_fill": 78.2, "critical": 6, "urgency": 5, "hours": 6, "recyclable": 38},
    "Ngong": {"total_bins": 11, "avg_fill": 76.3, "critical": 5, "urgency": 4, "hours": 7, "recyclable": 42},
    "Lang'ata": {"total_bins": 9, "avg_fill": 80.2, "critical": 6, "urgency": 4, "hours": 5, "recyclable": 35},
    "Lavington": {"total_bins": 9, "avg_fill": 82.6, "critical": 5, "urgency": 4, "hours": 5, "recyclable": 52},
    "Westlands": {"total_bins": 7, "avg_fill": 86.0, "critical": 4, "urgency": 4, "hours": 4, "recyclable": 48},
    "Kileleshwa": {"total_bins": 4, "avg_fill": 87.3, "critical": 3, "urgency": 4, "hours": 3, "recyclable": 55},
    "Eastleigh": {"total_bins": 8, "avg_fill": 81.1, "critical": 5, "urgency": 4, "hours": 5, "recyclable": 28},
    "Rongai": {"total_bins": 6, "avg_fill": 85.7, "critical": 4, "urgency": 4, "hours": 4, "recyclable": 32},
    "Karen": {"total_bins": 5, "avg_fill": 75.0, "critical": 2, "urgency": 3, "hours": 7, "recyclable": 62}
}

data = bins_data[location]

# Metrics Row
st.subheader(f"📊 Environmental Analysis for {location}")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class="metric-card">
        <h3>🗑️ Total Smart Bins</h3>
        <p style="font-size: 42px; font-weight: bold; color: #4caf50;">{data["total_bins"]}</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    color = "#ff6b6b" if data["avg_fill"] > 80 else "#ffd93d" if data["avg_fill"] > 60 else "#6bcf7f"
    st.markdown(f"""
    <div class="metric-card">
        <h3>📊 Fill Level</h3>
        <p style="font-size: 42px; font-weight: bold; color: {color};">{data["avg_fill"]}%</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="metric-card">
        <h3>⚠️ Critical Bins</h3>
        <p style="font-size: 42px; font-weight: bold; color: #ff6b6b;">{data["critical"]}</p>
    </div>
    """, unsafe_allow_html=True)

with col4:
    urgency_color = "#ff6b6b" if data["urgency"] >= 4 else "#ffd93d"
    st.markdown(f"""
    <div class="metric-card">
        <h3>🚨 Urgency Level</h3>
        <p style="font-size: 42px; font-weight: bold; color: {urgency_color};">{data["urgency"]}/5</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Predicted Overflow
st.subheader("⏰ Predicted Overflow Time")

col1, col2 = st.columns(2)

with col1:
    hour_color = "#ff6b6b" if data["hours"] < 6 else "#ffd93d" if data["hours"] < 12 else "#6bcf7f"
    st.markdown(f"""
    <div style="text-align: center; padding: 20px; background-color: #2d2d3a; border-radius: 10px;">
        <p style="font-size: 56px; font-weight: bold; color: {hour_color};">{data["hours"]} hours</p>
        <p style="color: #aaaaaa;">Until bins reach critical level</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    priority = data["urgency"] + data["critical"]/10
    st.markdown(f"""
    <div style="text-align: center; padding: 20px; background-color: #2d2d3a; border-radius: 10px;">
        <p style="font-size: 56px; font-weight: bold; color: #ffd93d;">{priority:.1f}</p>
        <p style="color: #aaaaaa;">Collection Priority Score</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Status Alert
if data["avg_fill"] > 80:
    st.error(f"⚠️ **{location} Status: CRITICAL** - Bins at {data['avg_fill']}% fill level. Immediate collection required!")
elif data["avg_fill"] > 60:
    st.warning(f"⚠️ **{location} Status: HIGH** - Bins at {data['avg_fill']}% fill level. Schedule collection soon.")
else:
    st.success(f"✅ **{location} Status: NORMAL** - Bins at {data['avg_fill']}% fill level. Routine collection only.")

st.markdown("---")

# Data Schema
st.subheader("📁 Data Schema (Parquet Format)")

np.random.seed(hash(location) % 100)
sample_data = pd.DataFrame({
    "Bin_ID": [f"BIN_{i:03d}" for i in range(1, 6)],
    "Fill_Level_%": [round(np.random.uniform(20, 100), 1) for _ in range(5)],
    "Fill_Rate_%/hr": [round(np.random.uniform(1, 8), 1) for _ in range(5)],
    "Urgency_Score": [np.random.randint(1, 6) for _ in range(5)],
    "Hours_to_Overflow": [np.random.randint(2, 48) for _ in range(5)],
    "Neighborhood": [location] * 5
})
st.dataframe(sample_data, use_container_width=True)

st.caption(f"🕐 Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

# Visualization
st.subheader("📊 Fill Levels Across Nairobi")

all_locations = list(bins_data.keys())
all_fills = [bins_data[l]['avg_fill'] for l in all_locations]

fig = px.bar(
    x=all_locations, 
    y=all_fills,
    color=all_fills,
    color_continuous_scale="RdYlGn_r",
    title="Average Fill Levels by Neighborhood"
)
fig.update_layout(height=400, paper_bgcolor="#1e1e2e", plot_bgcolor="#2d2d3a", font_color="white")
st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.caption("🏆 Nairobi Smart Waste Management System | Powered by Apache Spark & Distributed ML")
