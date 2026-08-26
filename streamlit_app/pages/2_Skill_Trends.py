import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
from collections import Counter
import ast

st.set_page_config(page_title="Skill Trends", page_icon="📈", layout="wide")

st.markdown("""
    <style>
    .block-container { 
        padding-top: 1rem !important;
    }
    .page-title {
        font-size: 3rem !important;
        font-weight: 800;
        color: #f59e0b;
        margin-bottom: 1rem;
    }
    .chart-title {
        font-size: 1.3rem;
        font-weight: 600;
        color: #f59e0b;
        margin-bottom: 0.5rem;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
st.markdown('<p class="page-title">📈 Skill Trends</p>', unsafe_allow_html=True)
st.divider()

import os
df = pd.read_csv(os.path.join(os.path.dirname(__file__), "../data/clean_jobs.csv"))
plt.style.use('dark_background')

# Chart 1
st.markdown('<p class="chart-title">🔥 Top 20 In-Demand Skills</p>', unsafe_allow_html=True)
all_tags = [tag for tags in df['tags'].dropna() for tag in ast.literal_eval(tags)]
tag_counts = Counter(all_tags)
fig, ax = plt.subplots(figsize=(12, 7))
pd.DataFrame(tag_counts.most_common(20), columns=['Skill', 'Count']).set_index('Skill').plot(kind='barh', ax=ax, color='#f59e0b', legend=False)
ax.set_xlabel("Count", color='white')
ax.tick_params(colors='white', labelsize=9)
ax.set_facecolor('#1e293b')
fig.patch.set_facecolor('#1e293b')
plt.tight_layout()
st.pyplot(fig)

st.divider()

# Chart 2
st.markdown('<p class="chart-title">💼 Top 10 Job Titles</p>', unsafe_allow_html=True)
fig, ax = plt.subplots(figsize=(12, 6))
df['title'].value_counts().head(10).plot(kind='barh', ax=ax, color='#f59e0b')
ax.set_xlabel("Job Count", color='white')
ax.tick_params(colors='white', labelsize=9)
ax.set_facecolor('#1e293b')
fig.patch.set_facecolor('#1e293b')
plt.tight_layout()
st.pyplot(fig)