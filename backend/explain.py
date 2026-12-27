import os
import joblib
import shap
import pandas as pd
import numpy as np

from pathlib import Path


# =====================================================
# 1. PROJECT PATHS
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "credit_risk_models.pkl"

DATA_PATH = BASE_DIR / "data" / "raw" / "synthetic_credit_data_v1.csv"


# =====================================================
# 2. LOAD TRAINED MODELS
# =====================================================

saved_data = joblib.load(MODEL_PATH)

models = saved_data["models"]
scaler = saved_data["scaler"]
feature_columns = saved_data["feature_columns"]
raw_features = saved_data["raw_features"]


# =====================================================
# 3. PREPARE BORROWER INPUT
# =====================================================

def prepare_input(borrower_data):

    input_df = pd.DataFrame([borrower_data])

    input_df = input_df[raw_features]

    input_df = pd.get_dummies(
        input_df,
        columns=["occupation"],
        dtype=int
    )

    input_df = input_df.reindex(
        columns=feature_columns,
        fill_value=0
    )

    input_scaled = scaler.transform(input_df.to_numpy())

    return input_scaled


# =====================================================
# 4. PREPARE BACKGROUND DATA
# =====================================================

def prepare_background_data(sample_size=100):

    df = pd.read_csv(DATA_PATH)

    X = df.drop(
        columns=["loan_status", "borrower_id"]
    )

    X = X[raw_features]

    X = pd.get_dummies(
        X,
        columns=["occupation"],
        dtype=int
    )

    X = X.reindex(
        columns=feature_columns,
        fill_value=0
    )

    # Use a reproducible sample as SHAP background data
    X = X.sample(
        n=min(sample_size, len(X)),
        random_state=42
    )

    X_scaled = scaler.transform(X.to_numpy())

    return X_scaled


# =====================================================
# 5. GENERATE SHAP EXPLANATION
# =====================================================

def explain_prediction(borrower_data, model_name="Random Forest"):

    if model_name not in models:
        raise ValueError(
            f"Unknown model: {model_name}. "
            f"Available models: {list(models.keys())}"
        )

    # For this first implementation, use tree-based models.
    supported_models = [
        "Decision Tree",
        "Random Forest",
        "XGBoost"
    ]

    if model_name not in supported_models:
        raise ValueError(
            "This first SHAP implementation supports "
            "Decision Tree, Random Forest, and XGBoost."
        )

    model = models[model_name]

    # Prepare borrower and background data
    input_scaled = prepare_input(borrower_data)

    background = prepare_background_data()

    # Create TreeExplainer
    explainer = shap.TreeExplainer(
        model,
        data=background,
        feature_perturbation="interventional"
    )

    # Calculate SHAP values
    shap_values = explainer.shap_values(input_scaled)

    # Identify class 1 (Low Risk)
    class_index = list(model.classes_).index(1)

    # Handle different SHAP output formats
    if isinstance(shap_values, list):

        values = shap_values[class_index][0]

    else:

        shap_values = np.asarray(shap_values)

        if shap_values.ndim == 3:
            values = shap_values[0, :, class_index]
        else:
            values = shap_values[0]

    # Extract base value
    base_value = explainer.expected_value

    if isinstance(base_value, (list, np.ndarray)):
        base_value = np.asarray(base_value).flatten()[class_index]

    base_value = float(base_value)

    # Build feature contribution table
    explanation_df = pd.DataFrame({
        "feature": feature_columns,
        "shap_value": values
    })

    explanation_df["impact"] = np.where(
        explanation_df["shap_value"] >= 0,
        "Supports Low Risk",
        "Supports High Risk"
    )

    explanation_df["absolute_impact"] = (
        explanation_df["shap_value"].abs()
    )

    explanation_df = explanation_df.sort_values(
        by="absolute_impact",
        ascending=False
    )

    # Return top 10 important features
    top_features = explanation_df.head(10)

    return {
        "model": model_name,
        "explained_class": "Low Risk (Class 1)",
        "base_value": base_value,
        "features": top_features[
            ["feature", "shap_value", "impact"]
        ].to_dict(orient="records")
    }


# =====================================================
# 6. TEST THE SHAP MODULE
# =====================================================

if __name__ == "__main__":

    sample_borrower = {
        "age": 28,
        "occupation": "Salaried",
        "monthly_income": 45000,
        "income_consistency_score": 0.85,
        "utility_delay_days": 2,
        "debt_to_income_ratio": 0.30,
        "active_loans": 1,
        "upi_transactions": 45,
        "previous_default": 0
    }

    result = explain_prediction(
        sample_borrower,
        model_name="Random Forest"
    )

    print("\nSHAP EXPLANATION")
    print("================")

    print("Model:", result["model"])
    print("Explained class:", result["explained_class"])
    print("Base value:", result["base_value"])

    print("\nTop contributing features:")

    for feature in result["features"]:
        print(
            feature["feature"],
            "| SHAP:",
            round(feature["shap_value"], 5),
            "|",
            feature["impact"]
        )

