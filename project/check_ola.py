import pandas as pd

df_e = pd.read_excel("E:\\project\\electric_bikes_100000_km_fixed.xlsx")
df_f = pd.read_excel("E:\\project\\fuel_bikes_100000_km_fixed.xlsx")

print("Ola Electric in df_e:", "Ola Electric" in df_e["Bike Brand"].values)
print("Ola Electric in df_f:", "Ola Electric" in df_f["Bike Brand"].values)

if "Ola Electric" in df_f["Bike Brand"].values:
    print(df_f[df_f["Bike Brand"] == "Ola Electric"]["Bike Name"].unique())
