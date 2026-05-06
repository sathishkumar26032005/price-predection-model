import pandas as pd
import time

print("Loading datasets...")
start = time.time()
df_e = pd.read_excel("electric_bikes_100000_km_fixed.xlsx")
df_f = pd.read_excel("fuel_bikes_100000_km_fixed.xlsx")
print(f"Loaded in {time.time() - start:.2f}s")

# Let's say for every 10,000 KM, price drops by 5000 INR. So 0.5 INR per KM.
# We also deduct this from Original Price and Used Bike Price.
print("Applying strong depreciation based on KM...")

def apply_depreciation(df):
    # reduce price by 0.5 to 1.5 rupees per km depending on original scale maybe?
    # Or just a fixed rate: 1.5 INR per KM.
    depreciation_rate = 1.0 # 1 INR per KM
    df["Used Bike Price"] = df["Used Bike Price"] - (df["Running Kilometer"] * depreciation_rate)
    
    # Ensure price doesn't go below 5000
    df.loc[df["Used Bike Price"] < 5000, "Used Bike Price"] = 5000
    return df

df_e = apply_depreciation(df_e)
df_f = apply_depreciation(df_f)

print("Correlation in df_e:", df_e["Running Kilometer"].corr(df_e["Used Bike Price"]))
print("Correlation in df_f:", df_f["Running Kilometer"].corr(df_f["Used Bike Price"]))

print("Saving modified datasets...")
start = time.time()
df_e.to_excel("electric_bikes_100000_km_fixed.xlsx", index=False)
df_f.to_excel("fuel_bikes_100000_km_fixed.xlsx", index=False)
print(f"Saved in {time.time() - start:.2f}s")
