import streamlit as st
import pandas as pd

st.set_page_config(page_title="Raw Data", page_icon="🗂️", layout="wide")

st.markdown("""
    <style>
    .block-container { padding-top: 4.5rem !important; }
    .page-title {
        font-size: 3.5rem !important;
        font-weight: 800;
        color: #f59e0b;
        margin-bottom: 0.5rem;
    }
    .page-subtitle {
        color: #94a3b8;
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown('<p class="page-title">🗂️ Raw Job Data</p>', unsafe_allow_html=True)
st.markdown('<p class="page-subtitle">Browse, filter and download the complete job dataset</p>', unsafe_allow_html=True)
st.divider()


import os
df = pd.read_csv(os.path.join(os.path.dirname(__file__), "../data/clean_jobs.csv"))
# Filters row
col1, col2, col3 = st.columns(3)

with col1:
    locations = ["All"] + list(df['location'].dropna().unique())
    selected_location = st.selectbox("📍 Filter by Location", locations)

with col2:
    companies = ["All"] + list(df['company'].dropna().unique())
    selected_company = st.selectbox("🏢 Filter by Company", companies)

with col3:
    st.markdown("<br>", unsafe_allow_html=True)
    st.download_button(
        label="⬇️ Download CSV",
        data=df.to_csv(index=False),
        file_name="jobs.csv",
        mime="text/csv",
        use_container_width=True
    )

# Apply filters
if selected_location != "All":
    df = df[df['location'] == selected_location]
if selected_company != "All":
    df = df[df['company'] == selected_company]

# Stats
st.markdown(f"**{len(df)} jobs** found")
st.divider()

# Table
st.dataframe(df, use_container_width=True, height=500)