import pandas as pd

df_e = pd.read_excel("electric_bikes_100000_km_fixed.xlsx")
df_f = pd.read_excel("fuel_bikes_100000_km_fixed.xlsx")

print("Electric bikes 'Used Bike Price' summary:")
print(df_e['Used Bike Price'].describe())

print("\nFuel bikes 'Used Bike Price' summary:")
print(df_f['Used Bike Price'].describe())
