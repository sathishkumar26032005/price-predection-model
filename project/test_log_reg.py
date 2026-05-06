import joblib
import pandas as pd

log_model = joblib.load("E:\\project\\logistic_regression_model.joblib")

data = pd.DataFrame([{
    "Bike Brand": "Ola Electric", 
    "Bike Name": "S1", 
    "Bike Model": "2021 Drum",
    "Running Kilometer": 17500
}])

pred = log_model.predict(data)[0]
print("LogReg prediction:", pred)
