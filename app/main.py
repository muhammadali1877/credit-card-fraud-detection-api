import joblib
import pandas as pd
from typing import List
from fastapi import FastAPI
from app.schemas import Transaction
from fastapi import HTTPException
from pathlib import Path

app = FastAPI(
    title="Credit Card Fraud Detection API",
    description="Predicts whether a transaction is fraudulent using a trained Random Forest pipeline.",
    version="1.0.0"
)

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "model" / "fraud_pipeline.pkl"

model = joblib.load(MODEL_PATH)


@app.get("/")
def root():
    return {"message": "Fraud Detection API is running"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/predict")
def predict(transaction: Transaction):
    input_df = pd.DataFrame([transaction.model_dump()])

    proba = model.predict_proba(input_df)[0][1]

    if proba < 0.2:
        risk_level = "LOW"
    elif proba < 0.5:
        risk_level = "MEDIUM"
    else:
        risk_level = "HIGH"

    prediction = int(proba >= 0.5)

    return {
        "fraud_probability": round(float(proba), 6),
        "fraud_prediction": prediction,
        "risk_level": risk_level
    }


@app.post("/predict_batch")
def predict_batch(transactions: List[Transaction]):
    if len(transactions) == 0:
        raise HTTPException(status_code=400, detail="No transactions provided.")

    if len(transactions) > 1000:
        raise HTTPException(status_code=400, detail="Maximum 1000 transactions allowed per request.")

    input_df = pd.DataFrame([t.model_dump() for t in transactions])
    probabilities = model.predict_proba(input_df)[:, 1]

    results = []
    for proba in probabilities:
        if proba < 0.2:
            risk_level = "LOW"
        elif proba < 0.5:
            risk_level = "MEDIUM"
        else:
            risk_level = "HIGH"

        prediction = int(proba >= 0.5)

        results.append({
            "fraud_probability": round(float(proba), 6),
            "fraud_prediction": prediction,
            "risk_level": risk_level
        })

    fraud_count = sum(r["fraud_prediction"] for r in results)
    low_risk_count = sum(1 for r in results if r["risk_level"] == "LOW")
    medium_risk_count = sum(1 for r in results if r["risk_level"] == "MEDIUM")
    high_risk_count = sum(1 for r in results if r["risk_level"] == "HIGH")

    return {
        "total_transactions": len(results),
        "fraud_predictions": fraud_count,
        "low_risk": low_risk_count,
        "medium_risk": medium_risk_count,
        "high_risk": high_risk_count,
        "results": results
    }

@app.get("/model-info")
def model_info():
    return {
        "model_name": "RandomForestClassifier",
        "use_case": "Credit Card Fraud Detection",
        "roc_auc": 0.9623,
        "features": 30,
        "batch_limit": 1000
    }