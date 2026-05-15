import time
import joblib
import numpy as np
import pandas as pd

from fastapi import FastAPI
from pydantic import BaseModel

from prometheus_client import (
    Counter,
    Histogram,
    generate_latest
)

from fastapi.responses import Response

# =====================================================
# LOAD MODEL
# =====================================================

model = joblib.load("../Membangun_model/heart_disease_model.pkl")

# =====================================================
# FASTAPI INIT
# =====================================================

app = FastAPI(title="Heart Disease Prediction API")

# =====================================================
# PROMETHEUS METRICS
# =====================================================

REQUEST_COUNT = Counter(
    'request_count',
    'Total prediction requests'
)

PREDICTION_COUNT = Counter(
    'prediction_count',
    'Total predictions made'
)

REQUEST_LATENCY = Histogram(
    'request_latency_seconds',
    'Prediction latency'
)

# =====================================================
# INPUT SCHEMA
# =====================================================

class HeartData(BaseModel):
    age: float
    sex: float
    chest_pain_type: float
    resting_bps: float
    cholesterol: float
    fasting_blood_sugar: float
    resting_ecg: float
    max_heart_rate: float
    exercise_angina: float
    oldpeak: float
    st_slope: float

# =====================================================
# ROOT ENDPOINT
# =====================================================

@app.get("/")
def home():
    return {
        "message": "Heart Disease Prediction API Running"
    }

# =====================================================
# PREDICTION ENDPOINT
# =====================================================

@app.post("/predict")
def predict(data: HeartData):

    start_time = time.time()

    REQUEST_COUNT.inc()

    input_df = pd.DataFrame([{
        "age": data.age,
        "sex": data.sex,
        "chest pain type": data.chest_pain_type,
        "resting bps": data.resting_bps,
        "cholesterol": data.cholesterol,
        "fasting blood sugar": data.fasting_blood_sugar,
        "resting ecg": data.resting_ecg,
        "max heart rate": data.max_heart_rate,
        "exercise angina": data.exercise_angina,
        "oldpeak": data.oldpeak,
        "ST slope": data.st_slope
    }])

    prediction = model.predict(input_df)[0]

    PREDICTION_COUNT.inc()

    latency = time.time() - start_time

    REQUEST_LATENCY.observe(latency)

    return {
        "prediction": int(prediction),
        "latency_seconds": latency
    }

# =====================================================
# PROMETHEUS METRICS ENDPOINT
# =====================================================

@app.get("/metrics")
def metrics():
    return Response(
        generate_latest(),
        media_type="text/plain"
    )