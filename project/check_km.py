import joblib
import pandas as pd

reg_model = joblib.load("E:\\project\\linear_regression_model.joblib")

data_1 = pd.DataFrame([{
    "Bike Brand": "Bajaj", 
    "Bike Name": "Pulsar 150", 
    "Bike Model": "2018",
    "Running Kilometer": 0
}])

data_2 = pd.DataFrame([{
    "Bike Brand": "Bajaj", 
    "Bike Name": "Pulsar 150", 
    "Bike Model": "2018",
    "Running Kilometer": 40000
}])

pred_1 = reg_model.predict(data_1)[0]
pred_2 = reg_model.predict(data_2)[0]
print("Prediction @ 0 KM:", pred_1)
print("Prediction @ 40000 KM:", pred_2)

df_e = pd.read_excel("E:\\project\\electric_bikes_100000_km_fixed.xlsx")
print("Correlation in df_e:", df_e["Running Kilometer"].corr(df_e["Used Bike Price"]))

df_f = pd.read_excel("E:\\project\\fuel_bikes_100000_km_fixed.xlsx")
print("Correlation in df_f:", df_f["Running Kilometer"].corr(df_f["Used Bike Price"]))
