Azure Demand Forecasting & Capacity Optimization System
>	Project Overview
This project focuses on preparing historical cloud usage data for building a predictive system that forecasts demand for compute and storage resources. The objective is to support efficient capacity planning, reduce infrastructure waste, and improve resource allocation decisions.
_________________________________________
	Milestone 1 
Objective — Data Collection & Preparation
The goal of this milestone is to collect, clean, validate, and structure datasets so they are ready for machine learning modeling.
_________________________________________
> Tasks Completed
> 
•	Collected Azure usage dataset with regional and temporal attributes
•	Added external influencing variables relevant to demand trends
•	Cleaned dataset by handling missing values
•	Removed duplicate and inconsistent records
•	Standardized column formats
•	Validated numerical ranges and logical consistency
•	Generated new time-based features for analysis
________________________________________
📂 Project Files

•	dataset.csv → Raw dataset
•	milestone1.py → Data preprocessing script
•	LICENSE → MIT License file
________________________________________
🛠 Technologies Used

•	Python
•	Pandas
•	NumPy
•	Matplotlib
________________________________________
> Output of Milestone 1
A structured, clean, and validated dataset prepared for forecasting models and analytical processing.
________________________________________

 Milestone 2 — Feature Engineering & Data Wrangling
> Objective

The goal of this milestone is to enrich the cleaned dataset by engineering meaningful features and transforming it into a structured, model-ready format suitable for forecasting.

> Tasks Completed

• Identified key demand-driving features such as capacity planning, operational spend, reliability score, and economic indicators

• Engineered rolling statistical features (7-day rolling mean and standard deviation) to capture usage trends

• Created lag variables (1-day, 7-day, 14-day) to model temporal dependencies

• Added seasonality indicators including day of week, weekend flag, and quarter

• Detected and flagged demand spikes for anomaly awareness

• Applied categorical encoding for regional and service line variables

• Structured dataset with consistent time granularity and timestamp indexing

• Prepared final model-ready dataset for predictive modeling

> Output of Milestone 2

A fully feature-engineered and time-series structured dataset ready for forecasting model development.

________________________________________________________________________________

Milestone 3 — Model Development & Demand Forecasting

> Objective

The goal of this milestone is to implement predictive models using the feature-engineered dataset to forecast future cloud resource demand. This helps support proactive capacity planning and optimized infrastructure utilization.

Tasks Completed

• Selected resource_demand as the target variable for forecasting

• Split the model-ready dataset into training and testing sets

• Implemented XGBoost Regressor for machine learning based demand prediction

• Implemented ARIMA time-series model to forecast demand based on historical trends

• Trained both models using the prepared dataset

• Generated predictions for the testing data

• Evaluated model performance using regression metrics such as MAE, MSE, and RMSE

• Visualized actual vs predicted demand values to analyze model performance

> Project Files

• milestone1,2,3.ipynb → Model development and forecasting notebook

• milestone2_model_ready.csv → Feature-engineered dataset from Milestone-2

> Technologies Used

• Python
• Pandas
• NumPy
• Scikit-Learn
• XGBoost
• Statsmodels (ARIMA)
• Matplotlib

> Output of Milestone 3

Successful implementation of machine learning and time-series forecasting models that predict future cloud resource demand, enabling better planning for infrastructure capacity and operational efficiency.

________________________________________________________________________________

Milestone 4 — Forecast Integration & Capacity Planning

Objective

The goal of this milestone is to operationalize the forecasting models and integrate them into an Azure-based capacity planning workflow for real-time decision making.

Tasks Completed

• Loaded the trained XGBoost forecasting model for real-time demand prediction

• Generated predicted resource demand values using the model-ready dataset

• Implemented capacity planning logic to recommend actions such as scale up, maintain, or scale down resources

• Created automated forecast reports containing predicted demand and recommended actions

• Visualized actual demand and predicted demand trends for performance analysis

• Monitored forecast error to evaluate model stability over time

• Added retraining recommendation logic based on average forecast error

• Saved final forecast outputs and reports for operational use

📂 Project Files

• forecast_report.csv → Forecast report with predicted demand and recommended actions

• milestone4_final_output.csv → Final dataset containing predictions, errors, and capacity recommendations

• xgboost_model.pkl → Saved trained XGBoost model

• milestone1,2,3,4.ipynb → Combined notebook containing Milestone 1, 2, 3, and 4 implementation

> Additional Milestone 4 Automation Files

• retrain_model.py → Retrains the forecasting model using updated data and saves the new model file only if performance 
improves.

• scheduler.py → Automates periodic execution of forecasting, monitoring, and retraining tasks

• monitoring_log.csv → Stores model monitoring metrics such as RMSE, MAE, and directional accuracy over time

• scheduler_log.txt → Stores scheduler execution logs with timestamps and status of each run

Note:
All milestone code is included in a single Colab ipynb for simplicity. Separate Python files (retrain_model.py and scheduler.py) were created specifically to satisfy Milestone 4 automation and retraining requirements.


🛠 Technologies Used

• Python
• Pandas
• NumPy
• XGBoost
• Joblib
• Matplotlib

Output of Milestone 4

A forecast-driven capacity planning system capable of predicting cloud resource demand, generating automated recommendations, monitoring model performance, and supporting Azure infrastructure optimization.

________________________________________________________________________________
> DEPLOYMENT

The project has been successfully deployed using Render and FastAPI.

> Live Deployment Link

https://azure-demand-forecasting-capacity-agho.onrender.com

> Swagger UI Documentation

https://azure-demand-forecasting-capacity-agho.onrender.com/docs

> Available API Endpoints

> 1. Home Endpoint
* Endpoint: `/`
* Method: GET
* Purpose: Displays a success message showing that the API is running successfully.
Example Output:
```json
{
  "message": "Azure Demand Forecast API Running Successfully"
}
```
 > 2. Prediction Endpoint
* Endpoint: `/predict`
* Method: POST
* Purpose: Predicts demand based on CPU usage, memory usage, active users, and storage usage.
Sample Input:
```json
{
  "cpu_usage": 70,
  "memory_usage": 60,
  "active_users": 1500,
  "storage_usage": 80
}
```
Sample Output:
```json
{
  "predicted_demand": 123.45
}
```
> Technologies Used for Deployment

* FastAPI
* Uvicorn
* Render
* XGBoost
* Pandas
* Scikit-learn
________________________________________________________________________________

> DASHBOARD DEMO:

- Power BI Dashboard: [View Dashboard Demo Here](https://drive.google.com/file/d/1GR-pqvLhxo4adPYh1_JFirsXDfRuqpJd/view)






