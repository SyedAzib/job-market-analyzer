import streamlit as st
import pandas as pd
import joblib as jb
import numpy as np

st.set_page_config(page_title="Salary Predictor", page_icon="💰", layout="wide")

st.markdown("""
    <style>
    .block-container { padding-top: 2.5rem !important; }
    
    .page-title {
        font-size: 3rem !important;
        font-weight: 800;
        color: #f59e0b;
        margin-bottom: 0.5rem;
    }
    .page-subtitle {
        color: #94a3b8;
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }
    .result-card {
        background: linear-gradient(135deg, #1e293b, #0f172a);
        border-radius: 15px;
        padding: 30px;
        text-align: center;
        border: 2px solid #f59e0b;
        box-shadow: 0 4px 20px rgba(245, 158, 11, 0.3);
        margin-top: 1rem;
    }
    .result-value {
        font-size: 3rem;
        font-weight: 800;
        color: #f59e0b;
    }
    .result-label {
        color: #94a3b8;
        font-size: 1rem;
        margin-top: 8px;
    }
    .info-card {
        background: #1e293b;
        border-radius: 10px;
        padding: 20px;
        border: 1px solid #334155;
        margin-top: 1rem;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown('<p class="page-title">💰 Salary Predictor</p>', unsafe_allow_html=True)
st.markdown('<p class="page-subtitle">Select your skills and experience level to predict your expected salary</p>', unsafe_allow_html=True)
st.divider()

import os
model = jb.load(os.path.join(os.path.dirname(__file__), "../models/salary_model.pkl"))

# Two column layout
left, right = st.columns([1.5, 1])

with left:
    st.markdown("### 🛠️ Select Your Skills")
    selected_skills = st.multiselect(
        "Choose skills you have:",
        ['exec', 'digital nomad', 'dev', 'marketing',
         'customer support', 'ops', 'design', 'technical',
         'engineer', 'education'],
        help="Select all skills that apply to your profile"
    )

    st.markdown("### 📊 Experience Level")
    seniority = st.selectbox(
        "Select your seniority level:",
        ['Junior', 'Mid', 'Senior'],
        help="Junior: 0-2 years | Mid: 2-5 years | Senior: 5+ years"
    )

    st.markdown("<br>", unsafe_allow_html=True)
    predict_btn = st.button("🔮 Predict My Salary", use_container_width=True)

with right:
    st.markdown("### 📈 Prediction Result")
    
    features = ['exec', 'digital nomad', 'dev', 'marketing',
                'customer support', 'ops', 'design', 'technical',
                'engineer', 'education']

    input_dict = {skill: 1 if skill in selected_skills else 0
                  for skill in features}
    input_dict['seniority_level'] = {'Junior': 0, 'Mid': 1, 'Senior': 2}[seniority]
    input_dict['location_encoded'] = 0
    input_data = pd.DataFrame([input_dict])

    if predict_btn:
        predicted_salary = model.predict(input_data)[0]
        st.markdown(f"""
            <div class="result-card">
                <div class="result-value">${predicted_salary:,.0f}</div>
                <div class="result-label">💼 Estimated Annual Salary</div>
            </div>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # Salary range
        low = predicted_salary * 0.9
        high = predicted_salary * 1.1
        st.markdown(f"""
            <div class="info-card">
                <p style="color:#94a3b8; margin:0">📉 Low Estimate</p>
                <p style="color:#f59e0b; font-size:1.3rem; font-weight:700; margin:0">${low:,.0f}</p>
                <br>
                <p style="color:#94a3b8; margin:0">📈 High Estimate</p>
                <p style="color:#f59e0b; font-size:1.3rem; font-weight:700; margin:0">${high:,.0f}</p>
            </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
            <div class="result-card">
                <div style="font-size:3rem">🔮</div>
                <div class="result-label">Select skills and click Predict</div>
            </div>
        """, unsafe_allow_html=True)