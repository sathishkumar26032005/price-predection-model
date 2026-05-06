import pandas as pd
import json

df_e = pd.read_excel("E:\\project\\electric_bikes_100000_km_fixed.xlsx")
df_f = pd.read_excel("E:\\project\\fuel_bikes_100000_km_fixed.xlsx")

def get_mapping(df):
    mapping = {}
    for brand, group in df.groupby("Bike Brand"):
        b = str(brand).strip()
        names = sorted(list(set([str(n).strip() for n in group["Bike Name"].dropna()])))
        mapping[b] = names
    return mapping

e_map = get_mapping(df_e)
f_map = get_mapping(df_f)

df = pd.concat([df_e, df_f], ignore_index=True)
models = set([str(m).strip() for m in df["Bike Model"].dropna()])

# Add up-to-date models for 2025 and 2026 manually
for year in [2025, 2026]:
    for variant in ["ABS", "BS6", "Disc", "Drum", "Model"]:
        models.add(f"{year} {variant}")

models = sorted(list(models))

output = {
    "Electric": e_map,
    "Fuel": f_map,
    "models": models
}

with open("E:\\project\\options.json", "w", encoding="utf-8") as f:
    json.dump(output, f)

print("Updated options.json with Type splitting and extended recent models up to 2026.")
