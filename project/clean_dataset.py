import pandas as pd
import time

print("Loading datasets...")
start = time.time()
df_e = pd.read_excel("E:\\project\\electric_bikes_100000_km_fixed.xlsx")
df_f = pd.read_excel("E:\\project\\fuel_bikes_100000_km_fixed.xlsx")

def clean_df(df):
    for col in ["Bike Brand", "Bike Name", "Bike Model"]:
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip()
            # Some entries might have literal single/double quotes, e.g. 'Ola Electric'
            df[col] = df[col].str.replace("'", "", regex=False)
            df[col] = df[col].str.replace("\"", "", regex=False)
    return df

print("Cleaning strings...")
df_e = clean_df(df_e)
df_f = clean_df(df_f)

print("Saving datasets...")
df_e.to_excel("E:\\project\\electric_bikes_100000_km_fixed.xlsx", index=False)
df_f.to_excel("E:\\project\\fuel_bikes_100000_km_fixed.xlsx", index=False)
print(f"Done in {time.time()-start:.2f}s")
