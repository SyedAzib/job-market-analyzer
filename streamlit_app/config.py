import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "models", "salary_model.pkl")
DATA_PATH = os.path.join(BASE_DIR, "data", "clean_jobs.csv")