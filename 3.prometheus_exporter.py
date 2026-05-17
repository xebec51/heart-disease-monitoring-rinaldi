import time
import joblib
import psutil
import pandas as pd

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.responses import Response

from prometheus_client import (
    Counter,
    Histogram,
    Gauge,
    generate_latest
)

# Sesuaikan path dengan lokasi model Anda
model = joblib.load("../Membangun_model/heart_disease_model.pkl")

app = FastAPI(title="Heart Disease Prediction API")

REQUEST_COUNT = Counter('request_count', 'Total prediction requests')
PREDICTION_COUNT = Counter('prediction_count', 'Total predictions made')
REQUEST_LATENCY = Histogram('request_latency_seconds', 'Prediction latency')
ERROR_COUNT = Counter('error_count', 'Total API errors') # Metrik 4

SYSTEM_CPU_USAGE = Gauge('system_cpu_usage_percent', 'Current CPU usage percent')
SYSTEM_RAM_USAGE = Gauge('system_ram_usage_percent', 'Current RAM usage percent')

POSITIVE_PREDICTIONS = Counter('positive_predictions_total', 'Total positive heart disease predictions')
NEGATIVE_PREDICTIONS = Counter('negative_predictions_total', 'Total negative heart disease predictions')

HIGH_CHOLESTEROL_INPUT = Counter('high_cholesterol_inputs_total', 'Inputs with cholesterol > 240')
HIGH_BPS_INPUT = Counter('high_bps_inputs_total', 'Inputs with resting bps > 140')

def update_system_metrics():
    SYSTEM_CPU_USAGE.set(psutil.cpu_percent())
    SYSTEM_RAM_USAGE.set(psutil.virtual_memory().percent)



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


@app.get("/")
def home():
    return {"message": "Heart Disease Prediction API Running"}

@app.post("/predict")
def predict(data: HeartData):
    start_time = time.time()
    
    REQUEST_COUNT.inc()
    update_system_metrics()

    try:
        if data.cholesterol > 240:
            HIGH_CHOLESTEROL_INPUT.inc()
        if data.resting_bps > 140:
            HIGH_BPS_INPUT.inc()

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

        prediction = int(model.predict(input_df)[0])
        PREDICTION_COUNT.inc()

        if prediction == 1:
            POSITIVE_PREDICTIONS.inc()
        else:
            NEGATIVE_PREDICTIONS.inc()

        latency = time.time() - start_time
        REQUEST_LATENCY.observe(latency)

        return {
            "prediction": prediction,
            "latency_seconds": latency
        }

    except Exception as e:
        ERROR_COUNT.inc()
        raise HTTPException(status_code=500, detail=str(e))



@app.get("/metrics")
def metrics():
    update_system_metrics() 
    return Response(generate_latest(), media_type="text/plain")