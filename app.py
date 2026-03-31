<<<<<<< HEAD
from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import pickle

app = FastAPI(
    title="Azure Demand Forecast API",
    description="Forecasting and Capacity Planning API",
    version="1.0"
)

model = pickle.load(open("xgboost_model.pkl", "rb"))

class ForecastInput(BaseModel):
    cpu_usage: float
    memory_usage: float
    active_users: int
    storage_usage: float

@app.get("/")
def home():
    return {"message": "Azure Demand Forecast API Running Successfully"}

@app.post("/predict")
def predict(data: ForecastInput):
    sample_data = pd.DataFrame([{
        "cpu_usage": data.cpu_usage,
        "memory_usage": data.memory_usage,
        "active_users": data.active_users,
        "storage_usage": data.storage_usage
    }])

    prediction = model.predict(sample_data)

    return {
        "predicted_demand": float(prediction[0])
    }
=======
from flask import Flask, request, jsonify
import pandas as pd
import joblib

app = Flask(__name__)

model = joblib.load("xgboost_model.pkl")

def capacity_action(demand):
    if demand > 80:
        return "Scale Up Resources"
    elif demand < 40:
        return "Scale Down Resources"
    else:
        return "Maintain Current Capacity"

@app.route('/')
def home():
    return "Forecast Capacity Planning Model is Running Successfully"

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json

    input_data = pd.DataFrame([data])

    prediction = model.predict(input_data)[0]
    action = capacity_action(prediction)

    return jsonify({
        'predicted_demand': float(prediction),
        'recommended_action': action
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
>>>>>>> 957b324553fc17dae834b42307cc6f12375f74b6
