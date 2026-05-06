import pandas as pd

df_e = pd.read_excel("E:\\project\\electric_bikes_100000_km_fixed.xlsx")
print(df_e.columns.tolist())
print(df_e.head())
