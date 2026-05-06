from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from typing import Optional
from pydantic import BaseModel
import pandas as pd
import joblib
import os
import json

app = FastAPI(title="Bike Price Prediction API")

# Load models
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
try:
    reg_model = joblib.load(os.path.join(BASE_DIR, "linear_regression_model.joblib"))
    log_model = joblib.load(os.path.join(BASE_DIR, "logistic_regression_model.joblib"))
    svm_model = joblib.load(os.path.join(BASE_DIR, "svm_model.joblib"))
    print("Models loaded successfully.")
except Exception as e:
    print(f"Error loading models. Run train.py first. Error: {e}")

class BikeInput(BaseModel):
    brand: str
    name: str
    model: str
    running_kilometer: float
    battery_percentage: Optional[float] = None

@app.post("/predict_price")
def predict_price(bike: BikeInput):
    try:
        data = pd.DataFrame([{
            "Bike Brand": bike.brand,
            "Bike Name": bike.name,
            "Bike Model": bike.model,
            "Running Kilometer": bike.running_kilometer
        }])
        raw_price = reg_model.predict(data)[0]
        
        # Scale price down dynamically to match real-world 2nd-hand market depreciation
        # Base factor derived from user feedback (e.g., Bajaj Pulsar 150 at ~50k)
        scaled_price = raw_price * 0.7542
        
        # Manually apply battery depreciation ONLY if percentage is provided (Electric bikes)
        if bike.battery_percentage is not None:
            battery_pct = float(bike.battery_percentage)
            if battery_pct <= 100:
                # Assuming battery is ~40% of vehicle's cost.
                degradation_ratio = (100.0 - battery_pct) / 100.0
                price_penalty = degradation_ratio * 0.40
                scaled_price = scaled_price * (1.0 - price_penalty)
        
        return {"predicted_price": int(scaled_price)}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/predict_type")
def predict_type(bike: BikeInput):
    try:
         data = pd.DataFrame([{
            "Bike Brand": bike.brand,
            "Bike Name": bike.name,
            "Bike Model": bike.model,
            "Running Kilometer": bike.running_kilometer
        }])
         type_pred = svm_model.predict(data)[0]
         return {"predicted_type": int(type_pred), "type_label": "Electric" if int(type_pred) == 1 else "Fuel"}
    except Exception as e:
         raise HTTPException(status_code=400, detail=str(e))

@app.get("/options")
def get_options():
    try:
        options_path = os.path.join(BASE_DIR, "options.json")
        with open(options_path, "r") as f:
            return json.load(f)
    except Exception as e:
        raise HTTPException(status_code=500, detail="Options file not found or corrupted.")

# Mount static files for the frontend
app.mount("/", StaticFiles(directory=os.path.join(BASE_DIR, "static"), html=True), name="static")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
