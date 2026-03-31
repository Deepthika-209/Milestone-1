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