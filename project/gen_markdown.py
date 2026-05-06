import json
import os

with open("E:\\project\\options.json", "r") as f:
    data = json.load(f)

brands_names = data.get("brand_names", {})

markdown_content = "# 🏍️ Available Bike Brands and Names\n\n"
markdown_content += "Here is the comprehensive list of all bike brands and their specific models currently available in the dataset (and therefore in the dropdown options):\n\n"

for brand, names in sorted(brands_names.items()):
    markdown_content += f"## **{brand}**\n"
    for name in sorted(names):
        markdown_content += f"- {name}\n"
    markdown_content += "\n"

artifact_path = "C:\\Users\\sathe\\.gemini\\antigravity\\brain\\4cce1dc3-7507-4122-8559-d2f493f17cae\\bike_options_list.md"
with open(artifact_path, "w", encoding="utf-8") as out:
    out.write(markdown_content)

print(f"Generated markdown artifact at {artifact_path}")
