import joblib
import pandas as pd

svm_model = joblib.load("E:\\project\\svm_model.joblib")

data = pd.DataFrame([{
    "Bike Brand": "Ola Electric", 
    "Bike Name": "S1", 
    "Bike Model": "2021 Drum",
    "Running Kilometer": 17500
}])

pred = svm_model.predict(data)[0]
print("SVM prediction:", pred)
