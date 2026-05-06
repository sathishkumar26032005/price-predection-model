import joblib
import pandas as pd

log_model = joblib.load("E:\\project\\logistic_regression_model.joblib")
preprocessor = log_model.named_steps["prep"]
clf = log_model.named_steps["log"]

# get feature names out
num_features = ["Running Kilometer"]
cat_encoder = preprocessor.named_transformers_["cat"]
cat_features = cat_encoder.get_feature_names_out(["Bike Brand", "Bike Name", "Bike Model"])

all_features = num_features + list(cat_features)
coeffs = clf.coef_[0]

ola_idx = [i for i, f in enumerate(all_features) if "Ola Electric" in f]
for idx in ola_idx:
    print(all_features[idx], ":", coeffs[idx])

print("Intercept:", clf.intercept_[0])
brand_idx = [i for i, f in enumerate(all_features) if "Bike Brand_Ola Electric" == f]
if brand_idx:
    print("Exact Brand index coeff:", coeffs[brand_idx[0]])
