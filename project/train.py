import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    accuracy_score, r2_score
)
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LinearRegression, LogisticRegression
import joblib

print("Starting to load data...")
# -----------------------------
# LOAD DATA
# -----------------------------
df_e = pd.read_excel("E:\\project\\electric_bikes_100000_km_fixed.xlsx")
df_f = pd.read_excel("E:\\project\\fuel_bikes_100000_km_fixed.xlsx")

df_e["Type"] = 1   # electric
df_f["Type"] = 0   # fuel

df = pd.concat([df_e, df_f], ignore_index=True)

# -----------------------------
# FEATURES & TARGETS
# -----------------------------
X = df[[
    "Bike Brand", "Bike Name", "Bike Model",
    "Running Kilometer"
]]

y_reg = df["Used Bike Price"]      # regression target
y_clf = df["Type"]                 # classification target

cat_features = ["Bike Brand", "Bike Name", "Bike Model"]
num_features = ["Running Kilometer"]

preprocessor = ColumnTransformer(
    transformers=[
        ("num", StandardScaler(), num_features),
        ("cat", OneHotEncoder(handle_unknown="ignore"), cat_features)
    ]
)

print("Starting linear regression training...")
# -----------------------------
# LINEAR REGRESSION MODEL
# -----------------------------
reg_model = Pipeline([
    ("prep", preprocessor),
    ("lr", LinearRegression())
])

X_train_r, X_test_r, y_train_r, y_test_r = train_test_split(
    X, y_reg, test_size=0.2, random_state=42
)

reg_model.fit(X_train_r, y_train_r)
y_pred_r = reg_model.predict(X_test_r)

r2 = r2_score(y_test_r, y_pred_r)
print("Linear Regression R2 Score:", r2)

print("Starting logistic regression training...")
# -----------------------------
# LOGISTIC REGRESSION MODEL
# -----------------------------
log_model = Pipeline([
    ("prep", preprocessor),
    ("log", LogisticRegression(max_iter=2000))
])

X_train_c, X_test_c, y_train_c, y_test_c = train_test_split(
    X, y_clf, test_size=0.2, random_state=42, stratify=y_clf
)

log_model.fit(X_train_c, y_train_c)
y_pred_log = log_model.predict(X_test_c)

log_acc = accuracy_score(y_test_c, y_pred_log)
print("Logistic Regression Accuracy:", log_acc)

print("Starting RandomForest model training (replacing slow SVM)...")
# RANDOM FOREST (More deterministic for categorical matches like 'Ola Electric')
svm_model = Pipeline([
    ("prep", preprocessor),
    ("rf", RandomForestClassifier(n_estimators=50, max_depth=15, random_state=42))
])

svm_model.fit(X_train_c, y_train_c)
y_pred_svm = svm_model.predict(X_test_c)

svm_acc = accuracy_score(y_test_c, y_pred_svm)
print("SVM Accuracy:", svm_acc)

# SAVE MODELS
joblib.dump(reg_model, "E:\\project\\linear_regression_model.joblib")
joblib.dump(log_model, "E:\\project\\logistic_regression_model.joblib")
joblib.dump(svm_model, "E:\\project\\svm_model.joblib")

print("Models saved successfully in E:\\project")
