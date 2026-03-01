
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import numpy as np
import joblib
import os
from typing import List

app = FastAPI(
    title="Credit Card Fraud Detection API",
    description="ML API for fraud prediction using FastAPI",
    version="1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Transaction(BaseModel):
    time: float
    amount: float
    V_features: List[float]

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

model = None
time_scaler = None
amount_scaler = None

@app.on_event("startup")
def load_model():
    global model, time_scaler, amount_scaler

    try:
        model = joblib.load(os.path.join(BASE_DIR, "model.pkl"))
        time_scaler = joblib.load(os.path.join(BASE_DIR, "time_scaler.pkl"))
        amount_scaler = joblib.load(os.path.join(BASE_DIR, "amount_scaler.pkl"))
        print("✅ Model and scalers loaded successfully")

    except Exception as e:
        print(f"❌ Model loading failed: {e}")
        raise e


@app.get("/")
def home():
    return {"message": "Fraud Detection API Running Successfully 🚀"}


@app.get("/health")
def health_check():
    return {"status": "API is healthy"}


@app.post("/predict")
def predict(transaction: Transaction):

    if model is None:
        raise HTTPException(status_code=500, detail="Model not loaded")
    try:
       
        time = transaction.time
        amount = transaction.amount
        V_features = transaction.V_features

        # Validate PCA features
        if len(V_features) != 28:
            raise HTTPException(
                status_code=400,
                detail="V_features must contain exactly 28 values"
            )

       
        input_data = np.array(
            [time] + V_features + [amount]
        ).reshape(1, -1)

        
        input_data[0, 0] = time_scaler.transform([[time]])[0][0]
        input_data[0, -1] = amount_scaler.transform([[amount]])[0][0]

       
        fraud_prob = model.predict_proba(input_data)[0][1]

        threshold = 0.3
        prediction = 1 if fraud_prob >= threshold else 0

        
        return {
            "fraud_probability": float(fraud_prob),
            "prediction": prediction,
            "status": "FRAUD" if prediction == 1 else "SAFE"
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 10000))
    uvicorn.run(app, host="0.0.0.0", port=port)