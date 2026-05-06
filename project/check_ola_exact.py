import pandas as pd
df_e = pd.read_excel("E:\\project\\electric_bikes_100000_km_fixed.xlsx")

brands = df_e['Bike Brand'].unique().tolist()
print("Brands in df_e:", [repr(b) for b in brands if "Ola" in b])
