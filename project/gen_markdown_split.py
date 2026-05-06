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

markdown_content = "# 🏍️ Available Bike Brands and Names\n\n"
markdown_content += "Here is the comprehensive list of all bike brands and their specific models, separated by vehicle type:\n\n"

markdown_content += "## ⚡ Electric Bikes\n\n"
for brand, names in sorted(e_map.items()):
    markdown_content += f"### {brand}\n"
    for name in names:
        markdown_content += f"- {name}\n"
    markdown_content += "\n"

markdown_content += "## ⛽ Fuel-Based Bikes\n\n"
for brand, names in sorted(f_map.items()):
    markdown_content += f"### {brand}\n"
    for name in names:
        markdown_content += f"- {name}\n"
    markdown_content += "\n"

artifact_path = "C:\\Users\\sathe\\.gemini\\antigravity\\brain\\4cce1dc3-7507-4122-8559-d2f493f17cae\\bike_options_list_split.md"
with open(artifact_path, "w", encoding="utf-8") as out:
    out.write(markdown_content)

print(f"Generated split markdown artifact at {artifact_path}")
