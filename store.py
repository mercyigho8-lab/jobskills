import glob
import json
import sqlite3

import pandas as pd

# Open the newest collection file
latest = sorted(glob.glob("data/all_adverts_*.json"))[-1]
with open(latest, encoding="utf-8") as file:
    data = json.load(file)

# Keep only the details we need
rows = []
for job in data["results"]:
    rows.append({
        "id": job["id"],
        "title": job["title"],
        "company": job.get("company", {}).get("display_name", ""),
        "location": job.get("location", {}).get("display_name", ""),
        "created": job["created"],
        "description": job["description"],
    })
df = pd.DataFrame(rows)
print("Loaded:", len(df))

# 1. Remove repeated IDs
df = df.drop_duplicates(subset="id")
print("After removing repeated IDs:", len(df))

# 2. Find reposts: same title and company, keeping the newest
df = df.sort_values("created", ascending=False)
same = pd.DataFrame({
    "title": df["title"].str.lower().str.strip(),
    "company": df["company"].str.lower().str.strip(),
})
repost = same.duplicated() & (same["company"] != "")
print("Reposts found:", repost.sum())
print(df[repost][["title", "company", "location"]].head(10))
df = df[~repost]

# 3. Save to a SQLite database
connection = sqlite3.connect("data/jobs.db")
df.to_sql("jobs", connection, if_exists="replace", index=False)
total = connection.execute("SELECT COUNT(*) FROM jobs").fetchone()[0]
connection.close()
print("Rows in database:", total)