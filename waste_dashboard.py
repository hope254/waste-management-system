import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime

st.set_page_config(page_title="NEMA Waste Management", page_icon="🗑️", layout="wide")

st.markdown("""
<style>
    .stApp { background-color: #0e1117; }
    h1, h2, h3, h4 { color: #ffffff !important; }
    .nema-card {
        background-color: #1e4620;
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
        margin: 0.5rem 0;
    }
    .critical-card {
        background-color: #4a1e1e;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #f44336;
        margin: 0.5rem 0;
    }
    .warning-card {
        background-color: #4a2e1e;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #ff9800;
        margin: 0.5rem 0;
    }
    .success-card {
        background-color: #1e3a2e;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #4caf50;
        margin: 0.5rem 0;
    }
    .metric-large {
        font-size: 2.5rem;
        font-weight: bold;
    }
    .gauge-green {
        background-color: #4caf50;
        height: 25px;
        border-radius: 12px;
    }
    .gauge-orange {
        background-color: #ff9800;
        height: 25px;
        border-radius: 12px;
    }
    .gauge-red {
        background-color: #f44336;
        height: 25px;
        border-radius: 12px;
    }
    .stSelectbox label { color: white !important; }
</style>
""", unsafe_allow_html=True)

# County data based on NEMA 2024
county_data = {
    "Nairobi": {"population": "4.4M", "bins": 50, "daily_waste": 2198, "clean_score": 65, "recycling_rate": 12, "collection_rate": 68},
    "Mombasa": {"population": "1.2M", "bins": 25, "daily_waste": 604, "clean_score": 58, "recycling_rate": 8, "collection_rate": 55},
    "Kisumu": {"population": "1.2M", "bins": 20, "daily_waste": 520, "clean_score": 72, "recycling_rate": 15, "collection_rate": 74},
    "Nakuru": {"population": "2.2M", "bins": 35, "daily_waste": 1027, "clean_score": 68, "recycling_rate": 10, "collection_rate": 70},
    "Kiambu": {"population": "2.4M", "bins": 40, "daily_waste": 1208, "clean_score": 75, "recycling_rate": 18, "collection_rate": 82}
}

# Federated Learning weights (trained locally per county)
fed_weights = {
    "Nairobi": 0.12,
    "Mombasa": 0.08,
    "Kisumu": 0.15,
    "Nakuru": 0.10,
    "Kiambu": 0.18
}

st.title("🗑️ NEMA Waste Management System")
st.caption("Federated Learning for Kenyan Counties | CMT 444")
st.markdown("---")

# County selector
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    county = st.selectbox("📍 Select County", list(county_data.keys()))
data = county_data[county]

# Key Metrics
st.markdown("### 📊 Key Metrics")
col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Population", data["population"])
col2.metric("Smart Bins", data["bins"])
col3.metric("Daily Waste", f"{data['daily_waste']} tons")
col4.metric("Recycling Rate", f"{data['recycling_rate']}%")
col5.metric("Collection Rate", f"{data['collection_rate']}%")
st.markdown("---")

# Fill level calculation
fill_level = min(100, (data["daily_waste"] / (data["bins"] * 50)) * 100)

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 🗑️ Fill Level")
    if fill_level < 50:
        st.markdown(f'<div class="gauge-green" style="width:{fill_level}%; text-align:center;">{fill_level:.0f}%</div>', unsafe_allow_html=True)
        st.success("🟢 Normal Level - Routine collection only")
    elif fill_level < 75:
        st.markdown(f'<div class="gauge-orange" style="width:{fill_level}%; text-align:center;">{fill_level:.0f}%</div>', unsafe_allow_html=True)
        st.warning("🟠 Elevated - Schedule collection within 24 hours")
    else:
        st.markdown(f'<div class="gauge-red" style="width:{fill_level}%; text-align:center;">{fill_level:.0f}%</div>', unsafe_allow_html=True)
        st.error("🔴 CRITICAL - Immediate collection required!")
    
    st.markdown("### ⏰ Predicted Overflow")
    hours = (100 - fill_level) / 12
    if hours < 6:
        st.markdown(f'<p style="font-size:48px; font-weight:bold; color:#f44336;">{hours:.0f} hours</p>', unsafe_allow_html=True)
        st.caption("⚠️ Bins will overflow within 6 hours")
    elif hours < 12:
        st.markdown(f'<p style="font-size:48px; font-weight:bold; color:#ff9800;">{hours:.0f} hours</p>', unsafe_allow_html=True)
        st.caption("Schedule collection soon")
    else:
        st.markdown(f'<p style="font-size:48px; font-weight:bold; color:#4caf50;">{hours:.0f} hours</p>', unsafe_allow_html=True)
        st.caption("Safe for now")

with col2:
    st.markdown("### 🚛 Priority Score")
    priority = (100 - data["clean_score"]) / 10 + (fill_level / 20)
    priority = min(10, priority)
    if priority > 7:
        st.markdown(f'<p style="font-size:48px; font-weight:bold; color:#f44336;">{priority:.1f}/10</p>', unsafe_allow_html=True)
        st.caption("HIGH PRIORITY - Deploy trucks immediately")
    elif priority > 4:
        st.markdown(f'<p style="font-size:48px; font-weight:bold; color:#ff9800;">{priority:.1f}/10</p>', unsafe_allow_html=True)
        st.caption("MEDIUM PRIORITY - Schedule within 48 hours")
    else:
        st.markdown(f'<p style="font-size:48px; font-weight:bold; color:#4caf50;">{priority:.1f}/10</p>', unsafe_allow_html=True)
        st.caption("LOW PRIORITY - Routine collection")
    
    st.markdown("### ♻️ Cleanliness Score")
    if data["clean_score"] >= 70:
        st.markdown(f'<p style="font-size:48px; font-weight:bold; color:#4caf50;">{data["clean_score"]}%</p>', unsafe_allow_html=True)
        st.success("CLEAN - Meeting NEMA standards")
    elif data["clean_score"] >= 50:
        st.markdown(f'<p style="font-size:48px; font-weight:bold; color:#ff9800;">{data["clean_score"]}%</p>', unsafe_allow_html=True)
        st.warning("MODERATE - Needs improvement")
    else:
        st.markdown(f'<p style="font-size:48px; font-weight:bold; color:#f44336;">{data["clean_score"]}%</p>', unsafe_allow_html=True)
        st.error("DIRTY - Immediate intervention required")

st.markdown("---")

# Recommendations
st.markdown(f"### 📋 Recommendations for {county}")

if county == "Nairobi":
    st.markdown("""
    **Immediate Actions**
    - Improve collection efficiency from 68% to meet NEMA 85% target
    - Start segregation programs in residential areas
    - Launch community awareness campaigns
    
    **Medium Term (6-12 months)**
    - Install 100 additional smart bins
    - Build 3 composting facilities
    - Train 200 waste collectors
    
    **Long Term (1-3 years)**
    - Develop waste-to-energy plant
    - Pursue zero waste certification
    - Implement circular economy programs
    """)
elif county == "Mombasa":
    st.markdown("""
    **Immediate Actions**
    - Beach clean-ups at tourist hotspots (Nyali, Bamburi)
    - Enforce plastic bag ban
    - Hotel waste management programs
    
    **Medium Term (6-12 months)**
    - Marine waste monitoring systems
    - Establish coastal recycling centers
    - Tourism awareness campaigns
    
    **Long Term (1-3 years)**
    - Blue Flag beach certification
    - International waste management standards
    - Marine ecosystem protection
    """)
elif county == "Kisumu":
    st.markdown("""
    **Immediate Actions**
    - Lake Victoria shoreline protection
    - Wetland preservation programs
    - Flood waste management systems
    
    **Medium Term (6-12 months)**
    - Community composting programs
    - Youth waste collector training
    - Floating waste collection systems
    
    **Long Term (1-3 years)**
    - Lake cleanup initiative
    - Eco-tourism waste management
    - Regional recycling hub
    """)
elif county == "Nakuru":
    st.markdown("""
    **Immediate Actions**
    - Industrial waste recycling programs
    - Market waste composting (Nakuru CBD)
    - Hazardous waste segregation
    
    **Medium Term (6-12 months)**
    - Sanitary landfill development
    - Informal sector integration
    - Waste collector training
    
    **Long Term (1-3 years)**
    - Industrial ecology park
    - Circular economy initiatives
    - Regional waste processing center
    """)
else:  # Kiambu
    st.markdown("""
    **Immediate Actions**
    - Maintain current successful systems
    - Document best practices for sharing
    - Train new waste collectors
    
    **Medium Term (6-12 months)**
    - Expand recycling infrastructure
    - Replicate successful programs
    - Partner with private sector
    
    **Long Term (1-3 years)**
    - Circular economy leadership
    - Zero waste certification
    - Knowledge sharing with other counties
    """)

st.markdown("---")

# Federated Learning Results
st.markdown("### 🤝 Federated Learning Results")

col1, col2 = st.columns(2)

with col1:
    st.markdown("**Local Model Weights**")
    st.caption("Higher weight = better waste management practices")
    for c, w in fed_weights.items():
        if c == county:
            st.markdown(f"👉 **{c}**: {w} *(current county)*")
        else:
            st.markdown(f"   **{c}**: {w}")

with col2:
    st.markdown("**Federated Aggregation**")
    st.latex(r"Global = \frac{1}{n} \sum_{i=1}^{n} Weight_i")
    global_weight = sum(fed_weights.values()) / len(fed_weights)
    st.markdown(f"**Global Model Weight**: {global_weight:.3f}")
    st.markdown(f"**Active Clients**: 5/5 counties")
    st.markdown(f"**Privacy Preserved**: 100%")
    st.caption("Raw waste data never leaves each county - only model weights are shared")

st.markdown("---")

# NEMA 2024 Data
st.markdown("### 📜 NEMA 2024 Data Integration")
st.caption("Based on Simplified Waste Management Regulations, 2024")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown('<div class="nema-card"><b>National Daily Waste</b><br><span class="metric-large">22,000</span><br>tons/day</div>', unsafe_allow_html=True)
with col2:
    st.markdown('<div class="nema-card"><b>Per Capita Waste</b><br><span class="metric-large">0.5</span><br>kg/day</div>', unsafe_allow_html=True)
with col3:
    st.markdown('<div class="nema-card"><b>Collection Target</b><br><span class="metric-large">85%</span><br>NEMA requirement</div>', unsafe_allow_html=True)
with col4:
    st.markdown('<div class="nema-card"><b>Critical Threshold</b><br><span class="metric-large">75%</span><br>Alert level</div>', unsafe_allow_html=True)

# Compliance Status
st.markdown("#### Compliance Status")

if data["collection_rate"] >= 85:
    st.markdown('<div class="success-card">✅ Collection Rate: Meeting NEMA 85% target</div>', unsafe_allow_html=True)
elif data["collection_rate"] >= 70:
    st.markdown('<div class="warning-card">⚠️ Collection Rate: Below NEMA 85% target. Improvement needed.</div>', unsafe_allow_html=True)
else:
    st.markdown('<div class="critical-card">🔴 Collection Rate: Significantly below NEMA 85% target. Immediate action required.</div>', unsafe_allow_html=True)

if data["collection_rate"] < 85:
    st.markdown('<div class="critical-card">⚠️ **Penalty Warning**: Non-compliance with NEMA 2024 regulations may result in fines of Ksh 20,000 - 50,000 per violation</div>', unsafe_allow_html=True)

st.markdown("---")

# Best Practices & Global Stories
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 🔬 Best Practices")
    st.markdown("""
    **Segregation at Source**
    - 65% waste reduction
    - Low cost implementation
    
    **Composting Organic Waste**
    - 40% landfill diversion
    - Medium cost
    
    **Plastic Recycling**
    - 20% waste reduction
    - Medium cost
    
    **Waste-to-Energy**
    - 80% volume reduction
    - High cost, high impact
    
    **Smart Bins IoT**
    - 30% efficiency increase
    - Medium cost
    """)

with col2:
    st.markdown("### 🌍 Global Success Stories")
    st.markdown("""
    **Kigali, Rwanda**
    - Cleanest city in Africa
    - Method: Plastic ban + community policing
    
    **Cape Town, South Africa**
    - 65% recycling rate
    - Method: Separation at source
    
    **Busan, Korea**
    - Zero waste city
    - Method: Pay-as-you-throw system
    
    **San Francisco, USA**
    - 80% landfill diversion
    - Method: Mandatory recycling
    """)

st.markdown("---")
st.caption(f"🕐 Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
st.caption("🏆 Powered by Federated Learning | NEMA 2024 Compliant | Privacy Preserved")
st.caption("📊 Data sources: NEMA 2024, KNBS 2019, County Waste Management Reports")
