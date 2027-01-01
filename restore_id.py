import glob
import json
import re
import shutil

import pandas as pd

def simple(text):
    return re.sub(r"[^a-z0-9]", "", str(text).lower())[:150]

# Read everything as text, so other IDs aren't changed
labels = pd.read_csv("data/labels.csv", encoding="utf-8-sig",
                     encoding_errors="replace", dtype=str)

latest = sorted(glob.glob("data/all_adverts_*.json"))[-1]
with open(latest, encoding="utf-8") as file:
    jobs = json.load(file)["results"]

# Only look at your 30 labelled rows
for row in range(30):
    if pd.isna(labels.loc[row, "id"]):
        matches = [
            job["id"] for job in jobs
            if simple(job["title"]) == simple(labels.loc[row, "title"])
            and simple(job["description"]) == simple(labels.loc[row, "description"])
        ]
        print("Row", row + 2, "matches:", matches)
        if len(matches) == 1:
            labels.loc[row, "id"] = str(matches[0])
            shutil.copy("data/labels.csv", "data/labels_before_restore.csv")
            labels.to_csv("data/labels.csv", index=False, encoding="utf-8-sig")
            print("ID restored")