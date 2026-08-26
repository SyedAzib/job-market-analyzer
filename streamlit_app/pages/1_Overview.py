import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(page_title="Overview", page_icon="📊", layout="wide")

# Pehle CSS
st.markdown("""
    <style>
        .block-container { 
            padding-top: 2rem !important;
        }
    .page-title {
        font-size: 3rem !important;
        font-weight: 800;
        color: #f59e0b;
        margin-bottom: 1rem;
    }
    </style>
""", unsafe_allow_html=True)

# Phir heading
st.markdown('<p class="page-title">📊 Market Overview</p>', unsafe_allow_html=True)
st.divider()

import os
df = pd.read_csv(os.path.join(os.path.dirname(__file__), "../data/clean_jobs.csv"))
plt.style.use('dark_background')

col1, col2 = st.columns(2)

with col1:
    fig, ax = plt.subplots(figsize=(10, 6))
    df['location'].value_counts().head(10).plot(kind='barh', ax=ax, color='#f59e0b')
    ax.set_title("Top 10 Locations", color='white', fontsize=14, pad=15)
    ax.set_xlabel("Job Count", color='white')
    ax.tick_params(colors='white', labelsize=9)
    ax.set_facecolor('#1e293b')
    fig.patch.set_facecolor('#1e293b')
    plt.tight_layout()
    st.pyplot(fig)

with col2:
    fig, ax = plt.subplots(figsize=(10, 6))
    df['company'].value_counts().head(10).plot(kind='barh', ax=ax, color='#f59e0b')
    ax.set_title("Top 10 Companies", color='white', fontsize=14, pad=15)
    ax.set_xlabel("Job Count", color='white')
    ax.tick_params(colors='white', labelsize=9)
    ax.set_facecolor('#1e293b')
    fig.patch.set_facecolor('#1e293b')
    plt.tight_layout()
    st.pyplot(fig)