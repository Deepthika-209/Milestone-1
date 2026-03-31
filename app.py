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
