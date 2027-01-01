import glob
import json
import sqlite3

import pandas as pd

jobs = []
for name in sorted(glob.glob("data/all_adverts_*.json")):
    with open(name, encoding="utf-8") as file:
        jobs += json.load(file)["results"]

rows = []
for job in jobs:
    area = job.get("location", {}).get("area", [])
    rows.append({
        "id": job["id"],
        "title": job["title"],
        "company": job.get("company", {}).get("display_name", ""),
        "location": job.get("location", {}).get("display_name", ""),
        "region": area[1] if len(area) > 1 else "Unknown",
        "category": job.get("category", {}).get("label", ""),
        "salary_min": job.get("salary_min"),
        "salary_max": job.get("salary_max"),
        "salary_predicted": str(job.get("salary_is_predicted", "")),
        "created": job["created"],
        "description": job["description"],
    })

df = pd.DataFrame(rows).drop_duplicates(subset="id")
df = df.sort_values("created", ascending=False)
repeat = df.duplicated(subset=["title", "company", "location"])
df = df[~(repeat & (df["company"] != ""))]

connection = sqlite3.connect("data/jobs.db")
df.to_sql("jobs", connection, if_exists="replace", index=False)
connection.close()

print("Jobs saved:", len(df))
print(df["region"].value_counts())
stated = df["salary_min"].notna() & (df["salary_predicted"] != "1")
print("Adverts with a non-estimated salary:", stated.sum())