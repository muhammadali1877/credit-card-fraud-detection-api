# Credit Card Fraud Detection API

A production-style **Machine Learning API** for detecting fraudulent credit card transactions using a **Random Forest model** and **FastAPI**.

The system scores transactions and returns:

- Fraud probability
- Fraud prediction
- Risk level (LOW / MEDIUM / HIGH)

It also supports **batch scoring of multiple transactions**.

---

# Project Architecture

```
fraud-detection-api
│
├── app/                # FastAPI application
│   ├── main.py
│   ├── schemas.py
│   └── __init__.py
│
├── model/              # Trained ML model
│   └── fraud_pipeline.pkl
│
├── training/           # Training script
│   └── train_model.py
│
├── requirements.txt
└── README.md
```

---

# Dataset

This project uses the **Credit Card Fraud Detection dataset**.

Dataset characteristics:

| Property | Value |
|--------|-------|
Transactions | 284,807 |
Fraud Cases | 492 |
Fraud Ratio | 0.172% |
Features | 30 |

Features include:

```
Time
Amount
V1 – V28 (PCA transformed features)
```

Target variable:

```
Class
0 = Normal transaction
1 = Fraud transaction
```

The dataset is **extremely imbalanced**, making fraud detection challenging.

---

# Machine Learning Pipeline

The training pipeline performs:

1. Feature preprocessing
2. Scaling of numerical features
3. Random Forest classification
4. Model serialization for deployment

Pipeline structure:

```
Transaction Data
       ↓
ColumnTransformer
   ├─ StandardScaler(Time, Amount)
   └─ Passthrough(V1–V28)
       ↓
RandomForestClassifier
       ↓
Fraud Probability
```

Model performance:

| Metric | Score |
|------|------|
Precision | 0.94 |
Recall | 0.83 |
F1 Score | 0.88 |
ROC-AUC | 0.96 |

---

# Risk Scoring Logic

Instead of returning only a binary classification, the system categorizes transactions by **risk level**.

| Fraud Probability | Risk Level |
|------------------|-----------|
0 – 0.20 | LOW |
0.20 – 0.50 | MEDIUM |
> 0.50 | HIGH |

This approach mimics how **real fraud detection systems operate**.

---

# API Architecture

```
Client Request
      ↓
FastAPI Server
      ↓
Load Trained Pipeline
      ↓
Model Inference
      ↓
Fraud Probability + Risk Level
```

---

# API Endpoints

## Health Check

```
GET /
```

Response:

```json
{
  "message": "Fraud Detection API is running"
}
```

---

## Predict Single Transaction

```
POST /predict
```

Example request:

```json
{
  "Time": 10000,
  "V1": -1.35,
  "V2": 0.42,
  "V3": 1.12,
  "V4": -0.56,
  "V5": 0.08,
  "V6": -0.31,
  "V7": 0.22,
  "V8": -0.14,
  "V9": 0.45,
  "V10": -0.12,
  "V11": 0.67,
  "V12": -0.44,
  "V13": 0.19,
  "V14": -0.88,
  "V15": 0.11,
  "V16": -0.22,
  "V17": 0.09,
  "V18": -0.15,
  "V19": 0.04,
  "V20": 0.02,
  "V21": -0.05,
  "V22": 0.13,
  "V23": -0.01,
  "V24": 0.07,
  "V25": 0.03,
  "V26": -0.02,
  "V27": 0.01,
  "V28": 0.0,
  "Amount": 250
}
```

Example response:

```json
{
  "fraud_probability": 0.045,
  "fraud_prediction": 0,
  "risk_level": "LOW"
}
```

---

## Batch Prediction

```
POST /predict_batch
```

Allows scoring **multiple transactions in one request**.

Example request:

```json
[
  { transaction_1 },
  { transaction_2 }
]
```

Example response:

```json
{
  "total_transactions": 2,
  "fraud_predictions": 0,
  "low_risk": 2,
  "medium_risk": 0,
  "high_risk": 0,
  "results": [...]
}
```

Batch size limit:

```
Maximum 1000 transactions per request
```

---

# Running the Project

## Install dependencies

```
pip install -r requirements.txt
```

---

## Train the model

```
python training/train_model.py
```

This will generate:

```
model/fraud_pipeline.pkl
```

---

## Start the API server

```
uvicorn app.main:app --reload
```

Open API documentation:

```
http://127.0.0.1:8000/docs
```

---

# Technologies Used

- Python
- Scikit-learn
- FastAPI
- Uvicorn
- Pandas
- Joblib

---

# Future Improvements

Potential upgrades:

- Docker containerization
- Real-time streaming inference
- Model monitoring
- Feature drift detection
- Authentication for API endpoints

---

# Author

Muhammad Ali Azhar

Built as part of an **AI Engineering learning roadmap** focusing on:

- Machine Learning pipelines
- Model deployment
- Production APIs