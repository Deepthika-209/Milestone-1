
import pandas as pd
import numpy as np
import joblib
from sklearn.metrics import mean_squared_error
from xgboost import XGBRegressor

df = pd.read_csv("milestone2_model_ready.csv")

df["timestamp"] = pd.to_datetime(df[["year", "month", "day"]])

categorical_cols = ["region", "service_line", "cloud_sentiment_score"]

for col in categorical_cols:
    if col in df.columns:
        df[col] = df[col].astype("category").cat.codes

X = df.drop(columns=["resource_demand", "timestamp"])
y = df["resource_demand"]

split_index = int(len(df) * 0.8)

X_train = X[:split_index]
X_test = X[split_index:]

y_train = y[:split_index]
y_test = y[split_index:]

model = XGBRegressor(
    n_estimators=200,
    learning_rate=0.05,
    max_depth=6,
    random_state=42
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

new_rmse = np.sqrt(mean_squared_error(y_test, predictions))

baseline_rmse = 10

if new_rmse < baseline_rmse:
    joblib.dump(model, "xgboost_model.pkl")
    print("Model updated successfully")
else:
    print("Existing model retained")
