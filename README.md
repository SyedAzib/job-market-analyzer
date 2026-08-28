# 💼 Job Market Intelligence Dashboard

An end-to-end data science project that scrapes live job data, analyzes market trends, and predicts salaries using Machine Learning.

## 🔗 Live Demo
[👉 Click here to view the app](https://job-market-analyzer-7ukkjyal5e2gas9ufthmdi.streamlit.app/)

## 🎯 Project Overview
This project answers:
- Which skills are most in-demand in the job market?
- Which locations and companies have the most opportunities?
- What salary can you expect based on your skills and experience?

## 🧰 Tech Stack
| Tool | Purpose |
|------|---------|
| Python | Core language |
| Requests + BeautifulSoup | Web scraping |
| Pandas + NumPy | Data cleaning & analysis |
| SQLite | Database storage |
| Scikit-learn | ML salary prediction |
| Matplotlib + Seaborn | Visualizations |
| Streamlit | Interactive dashboard |
| Streamlit Cloud | Deployment |

## 📁 Project Structure

job_trend_project/
├── data/
│ ├── raw_jobs.csv ← scraped raw data
│ └── clean_jobs.csv ← cleaned data
├── database/
│ └── jobs.db ← SQLite database
├── models/
│ └── salary_model.pkl ← trained ML model
├── streamlit_app/
│ ├── app.py ← home page
│ └── pages/
│ ├── 1_Overview.py
│ ├── 2_Skill_Trends.py
│ ├── 3_Salary_Predictor.py
│ └── 4_Raw_Data.py
└── requirements.txt


## 📊 Dashboard Features
- **Home** — KPI cards (Total Jobs, Companies, Top Skill)
- **Overview** — Location & Company distribution charts
- **Skill Trends** — Top 20 in-demand skills analysis
- **Salary Predictor** — ML-powered salary prediction based on skills & experience
- **Raw Data** — Filterable job table with CSV download

## 🤖 Machine Learning
- **Algorithm:** Linear Regression
- **Features:** Binary skill columns, seniority level, location encoding
- **Performance:** R² Score = 0.60
- **Data:** 552 job postings scraped from RemoteOK API

## 🚀 How to Run Locally
```bash
git clone https://github.com/SyedAzib/job-market-analyzer.git
cd job-market-analyzer/streamlit_app
pip install -r requirements.txt
streamlit run app.py
```

## 👤 Author
**Syed Azib Waseem**
- 🔗 [LinkedIn](https://linkedin.com/in/syed-azib-waseem-815a01281)
- 💻 [GitHub](https://github.com/SyedAzib)