import os
import joblib 
import pandas as pd
from fastapi import FastAPI,HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
#Load the model
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "..",
    "models",
    "credit_risk_models.pkl"
)

saved_model = joblib.load(MODEL_PATH)
models=saved_model['models']
scaler=saved_model['scaler']
feature_columns=saved_model['feature_columns']
raw_features=saved_model['raw_features']

# Create FastAPI application
app = FastAPI(
    title="Credit Risk Prediction API",
    description="This API predicts the credit risk of a loan applicant based on their financial and personal information.",
    version="1.0.0",
)

#Frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in os.getenv("FRONTEND_URL", "http://localhost:8501,http://127.0.0.1:8501").split(",") if origin.strip()],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


#Input fields
class BorrowerData(BaseModel):
    age: int
    occupation: str
    monthly_income: float
    income_consistency_score: float
    utility_delay_days: int
    debt_to_income_ratio: float
    active_loans: int
    upi_transactions: int
    previous_default: int

#Prediction requests for a specific model
class PredictionRequest(BaseModel):
    model_name: str
    borrower_data: BorrowerData

#Prediction request for all models
class PredictAllRequest(BaseModel):
    borrower_data: BorrowerData   

#Input preprocessing function
def prepare_input(borrower):
    input_data=pd.DataFrame([borrower.model_dump()])
    input_data=input_data[raw_features]
    input_data=pd.get_dummies(
input_data, columns=['occupation'], dtype=int
    )
    input_data=input_data.reindex(columns=feature_columns, fill_value=0)
    input_scaled=scaler.transform(input_data)
    return input_scaled

#Generate prediction
def get_prediction(model, input_scaled):

    prediction = int(model.predict(input_scaled)[0])

    probabilities = model.predict_proba(input_scaled)[0]

    probability_map = {
        str(int(class_label)): float(probability)
        for class_label, probability
        in zip(model.classes_, probabilities)
    }

    return {
        "prediction": prediction,
        "risk_label": "Low Risk" if prediction == 1 else "High Risk",
        "probabilities": {
            "high_risk_probability": probability_map["0"],
            "low_risk_probability": probability_map["1"]
        }
    }

#Create API endpoint
@app.get("/health")
def health_check():
    return{
        "status":"API is running",
        "model_loaded":len(models)
    }
#List models
@app.get("/models")
def get_models():
    return{
        "available_models":list(models.keys()),
        "total_models":len(models)
    }

#Predict using one model
@app.post("/predict")
def predict(request: PredictionRequest):

    if request.model_name not in models:
        raise HTTPException(
            status_code=404,
            detail="Model not found"
        )

    input_scaled = prepare_input(request.borrower_data)

    model = models[request.model_name]

    result = get_prediction(model, input_scaled)

    return {
        "model": request.model_name,
        **result
    }

#Predict using all models
@app.post("/predict-all")
def predict_all(request: PredictAllRequest):

    input_scaled = prepare_input(request.borrower_data)

    results = {}

    for name, model in models.items():
        results[name] = get_prediction(model, input_scaled)

    return {
        "predictions": results
    }

# =====================================================
# SHAP EXPLANATION ENDPOINT
# =====================================================

from fastapi import HTTPException
from pydantic import BaseModel
from backend.explain import explain_prediction


class ExplainRequest(BaseModel):
    model_name: str = "Random Forest"
    borrower_data: BorrowerData


@app.post("/explain")
def explain(request: ExplainRequest):
    try:
        result = explain_prediction(
            request.borrower_data.model_dump(),
            model_name=request.model_name
        )
        return result

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"SHAP explanation failed: {str(e)}"
        )

# SHAP EXPLANATION ENDPOINT END
