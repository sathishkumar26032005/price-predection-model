import joblib
import pandas as pd

reg_model = joblib.load("E:\\project\\linear_regression_model.joblib")

data = pd.DataFrame([{
    "Bike Brand": "Bajaj", 
    "Bike Name": "Pulsar 150", 
    "Bike Model": "bs6",
    "Running Kilometer": 40000
}])

pred = reg_model.predict(data)[0]
print("Prediction:", pred)
print("Ratio:", 33000 / pred)
