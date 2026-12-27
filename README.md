# NOVA — Explainable Credit Risk Assessment

An end-to-end Machine Learning and Explainable AI application for predicting borrower credit risk using five classification algorithms, SHAP explainability, FastAPI, and Streamlit.

## 🚀 Live Project

| Component | Link |
|---|---|
| Live Streamlit Application | [Open Application](https://explainable-credit-risk-assessment-axeqdzwcwnbhrmrgqsoq2w.streamlit.app/) |
| Backend API | [Render API](https://credit-risk-assessment-api.onrender.com/) |
| API Health Check | [Health](https://credit-risk-assessment-api.onrender.com/health) |
| Available Models | [Models](https://credit-risk-assessment-api.onrender.com/models) |
| Swagger API Documentation | [API Docs](https://credit-risk-assessment-api.onrender.com/docs) |
| OpenAPI Schema | [OpenAPI](https://credit-risk-assessment-api.onrender.com/openapi.json) |
| GitHub Repository | [Source Code](https://github.com/banty1288/Explainable-credit-risk-assessment) |

## ✨ Features

- Credit risk prediction using five machine learning models.
- Individual model predictions.
- Comparative predictions across all five models.
- High-risk and low-risk probability estimates.
- SHAP-based explainability.
- Interactive Streamlit dashboard.
- FastAPI REST API.
- Live frontend and backend deployment.

## 🤖 Machine Learning Models

1. Logistic Regression
2. Decision Tree
3. Random Forest
4. XGBoost
5. Support Vector Machine (SVM)

## 📊 Model Evaluation

The following metrics were obtained during model evaluation. Precision, recall, and F1-score use Low Risk (class 1) as the positive class.

| Model | Accuracy | Precision | Recall | F1 Score | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 0.7910 | 0.7949 | 0.9892 | 0.8815 | 0.6852 |
| Decision Tree | 0.6745 | 0.8063 | 0.7708 | 0.7882 | 0.5463 |
| Random Forest | 0.7885 | 0.7980 | 0.9784 | 0.8790 | 0.6377 |
| XGBoost | 0.7900 | 0.7938 | 0.9898 | 0.8810 | 0.6689 |
| SVM | 0.7875 | 0.7926 | 0.9879 | 0.8796 | 0.5651 |

## 🧠 Explainable AI (SHAP)

The project integrates SHAP (SHapley Additive exPlanations) to interpret model predictions.

It helps users understand how individual input features contribute to a model's prediction, making the system more transparent and interpretable.

SHAP explanations describe model behavior; they do not establish causation.

## 📁 Dataset

The project uses **10,000 synthetic borrower records**.

Features include:

- Age
- Occupation
- Monthly income
- Income consistency score
- Utility delay days
- Debt-to-income ratio
- Active loans
- UPI transactions
- Previous default

**Target variable:** `loan_status`

- `0` — High Risk
- `1` — Low Risk

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit Frontend]
    B --> C[FastAPI REST API]
    C --> D[Input Validation]
    D --> E[Data Preprocessing]
    E --> F[Trained ML Models]
    F --> G[Risk Prediction]
    F --> H[SHAP Explainer]
    G --> I[API Response]
    H --> I
    I --> B
    B --> J[Interactive Dashboard]
```

## 🔌 API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | API health check |
| GET | `/models` | List available models |
| POST | `/predict` | Individual model prediction |
| POST | `/predict-all` | Compare all models |
| POST | `/explain` | SHAP explanation |

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn, XGBoost |
| Explainable AI | SHAP |
| Backend | FastAPI |
| Frontend | Streamlit |
| Visualization | Plotly |
| Deployment | Render, Streamlit Community Cloud |
| Version Control | Git, GitHub |

## 📂 Project Structure

```text
Credit-Risk-Assessment/
│
├── backend/
│   ├── main.py
│   └── explain.py
│
├── frontend/
│   └── app.py
│
├── data/
│   └── raw/
│       └── synthetic_credit_data_v1.csv
│
├── models/
│   └── credit_risk_models.pkl
│
├── notebooks/
│   └── 01_exploratory_data_analysis.ipynb
│
├── requirements.txt
├── render.yaml
└── README.md
```

## 💻 Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/banty1288/Explainable-credit-risk-assessment.git
cd Explainable-credit-risk-assessment
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it in Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the FastAPI backend

```bash
uvicorn backend.main:app --reload
```

Backend documentation: http://127.0.0.1:8000/docs

### 5. Start the Streamlit frontend

Open another terminal, activate the virtual environment, and run:

```bash
streamlit run frontend/app.py
```

## ☁️ Deployment

- **Backend:** Deployed on Render.
- **Frontend:** Deployed on Streamlit Community Cloud.
- **Communication:** Streamlit frontend connects to the deployed FastAPI backend.

## 🔮 Future Improvements

- Evaluate models using real, ethically sourced datasets.
- Improve model calibration and fairness evaluation.
- Add automated model monitoring.
- Expand explainability and model comparison features.
- Introduce authentication and production-grade API security.

## ⚠️ Disclaimer

This project uses synthetic data and is intended for educational and research purposes only. The models have not been validated for real-world lending decisions. Predictions should not be used as the sole basis for financial or credit decisions.

## 👨‍💻 Author

**Banty Kumar**  
B.Tech Electrical Engineering  
National Institute of Technology, Patna

---

⭐ If you find this project interesting, feel free to explore the repository and the live application.
