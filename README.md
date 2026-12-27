# NOVA – Explainable Credit Risk Assessment

An end-to-end Machine Learning project for credit risk prediction using five classification models, SHAP explainability, FastAPI, and Streamlit.

## Features
- Five machine learning classification models.
- Individual and comparative predictions.
- High-risk and low-risk probability estimates.
- SHAP-based explainability.
- FastAPI REST API.
- Interactive Streamlit dashboard.

## Machine Learning Models
1. Logistic Regression
2. Decision Tree
3. Random Forest
4. XGBoost
5. Support Vector Machine (SVM)

## Technology Stack
Python, Pandas, NumPy, Scikit-learn, XGBoost, SHAP, FastAPI, Streamlit, Plotly.

## Run Locally

Install dependencies:

    pip install -r requirements.txt

Start the backend:

    uvicorn backend.main:app --reload

Start the frontend in another terminal:

    streamlit run frontend/app.py

API documentation: http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /health | Health check |
| GET | /models | List available models |
| POST | /predict | Single-model prediction |
| POST | /predict-all | Compare all models |
| POST | /explain | SHAP explanation |

## Dataset
The project uses 10,000 synthetic borrower records.

- 0: High Risk
- 1: Low Risk

## Disclaimer
This project uses synthetic data and is intended for educational purposes. Its models are not validated for real-world lending decisions.

## Author
Banty Kumar
B.Tech Electrical Engineering
National Institute of Technology, Patna
