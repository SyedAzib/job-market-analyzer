import streamlit as st
import pandas as pd
from collections import Counter
import ast

st.set_page_config(
    page_title="Job Market Intelligence",
    page_icon="💼",
    layout="wide"
)

# Custom CSS
st.markdown("""
    <style>
    .block-container { padding: 3rem 3rem 1rem 3rem; }
    
    .metric-card {
        background: linear-gradient(135deg, #1e293b, #0f172a);
        border-radius: 15px;
        padding: 30px;
        text-align: center;
        border: 1px solid #f59e0b;
        box-shadow: 0 4px 15px rgba(245, 158, 11, 0.2);
    }
    .metric-value {
        font-size: 2.5rem;
        font-weight: 700;
        color: #f59e0b;
    }
    .metric-label {
        font-size: 1rem;
        color: #94a3b8;
        margin-top: 8px;
    }
    .header-title {
        font-size: 3.5rem !important;
        font-weight: 800;
        background: linear-gradient(90deg, #f59e0b, #ffffff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        padding-top: 1rem;
        margin-bottom: 0.5rem;
    }
    .header-subtitle {
        text-align: center;
        color: #94a3b8;
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown('<p class="header-title">💼 Job Market Intelligence Dashboard</p>', unsafe_allow_html=True)
st.markdown('<p class="header-subtitle">Real-time job market analysis powered by Machine Learning</p>', unsafe_allow_html=True)

st.divider()

import os
df = pd.read_csv(os.path.join(os.path.dirname(__file__), "../data/clean_jobs.csv"))

all_tags = [tag for tags in df['tags'].dropna() for tag in ast.literal_eval(tags)]
top_skill = Counter(all_tags).most_common(1)[0][0]

# KPI Cards
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{df.shape[0]}</div>
            <div class="metric-label">📋 Total Jobs</div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{df['company'].nunique()}</div>
            <div class="metric-label">🏢 Unique Companies</div>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-value">{top_skill.upper()}</div>
            <div class="metric-label">🔥 Top Skill</div>
        </div>
    """, unsafe_allow_html=True)