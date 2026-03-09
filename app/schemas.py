from pydantic import BaseModel, Field


class Transaction(BaseModel):
    Time: float = Field(..., examples=[10000.0])
    V1: float
    V2: float
    V3: float
    V4: float
    V5: float
    V6: float
    V7: float
    V8: float
    V9: float
    V10: float
    V11: float
    V12: float
    V13: float
    V14: float
    V15: float
    V16: float
    V17: float
    V18: float
    V19: float
    V20: float
    V21: float
    V22: float
    V23: float
    V24: float
    V25: float
    V26: float
    V27: float
    V28: float
    Amount: float = Field(..., examples=[250.0])

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "Time": 10000.0,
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
                    "V28": 0.00,
                    "Amount": 250.0
                }
            ]
        }
    }