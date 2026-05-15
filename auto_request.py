import requests
import random
import time

url = "http://127.0.0.1:8000/predict"

for i in range(50):
    data = {
        "age": random.randint(30, 80),
        "sex": random.randint(0, 1),
        "chest_pain_type": random.randint(0, 3),
        "resting_bps": random.randint(90, 180),
        "cholesterol": random.randint(150, 350),
        "fasting_blood_sugar": random.randint(0, 1),
        "resting_ecg": random.randint(0, 2),
        "max_heart_rate": random.randint(60, 200),
        "exercise_angina": random.randint(0, 1),
        "oldpeak": round(random.uniform(0, 5), 1),
        "st_slope": random.randint(0, 2)
    }

    response = requests.post(url, json=data)

    print(f"Request {i+1}: {response.status_code}")
    print(response.text)

    time.sleep(0.5)