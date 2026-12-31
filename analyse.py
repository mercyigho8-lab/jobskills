import json

import matplotlib.pyplot as plt
import pandas as pd

# 1. Open the file you saved
with open("data/all_adverts_2026-12-31.json", encoding="utf-8") as file:
    data = json.load(file)

# 2. Turn the adverts into a table and remove duplicates
df = pd.DataFrame(data["results"])
df = df.drop_duplicates(subset=["title", "description"])
print("Rows:", len(df))
print(df[["title", "created"]].head())

# 3. Count how many adverts mention each skill
skills = ["SQL", "Excel", "Python", "Power BI", "Tableau"]
text = df["title"] + " " + df["description"]

counts = {}
for skill in skills:
    found = text.str.contains(rf"\b{skill}\b", case=False)
    counts[skill] = found.sum()

results = pd.Series(counts).sort_values(ascending=False)
print(results)

# 4. Draw a bar chart
results.plot(kind="bar")
plt.title("Skills mentioned in data analyst advert previews")
plt.ylabel("Number of adverts")
plt.tight_layout()
plt.savefig("skills.png")
plt.show()

# What each part does
# Reads your saved file, so you don't need to ask Adzuna again.
# Makes a table (a DataFrame) with one row per advert, and shows the first five.
# Checks each advert for each skill. \b means "whole word only", and case=False ignores capitals.
# Draws the chart and saves it as skills.png.