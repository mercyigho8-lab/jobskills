import sqlite3

import pandas as pd

skills = ["Python", "SQL", "Excel", "Power BI", "Tableau", "R"]

labels = pd.read_csv("data/labels.csv", encoding="utf-8-sig",
                     encoding_errors="replace").head(30)

# Report and skip any row without an ID
for row in labels.index[labels["id"].isna()]:
    print("No ID in spreadsheet row", row + 2, "-", labels.loc[row, "title"])
labels = labels.dropna(subset=["id"])

# Turn 6018508388.0 back into 6018508388
ids = labels["id"].astype("int64").astype(str)

connection = sqlite3.connect("data/jobs.db")
df = pd.read_sql("SELECT * FROM job_skills", connection)
connection.close()
code = df.set_index("id").loc[ids]

print("Adverts compared:", len(labels))
for skill in skills:
    you = labels[skill].to_numpy() == 1
    found = (code[skill] == "yes").to_numpy()
    print(f"\n{skill}: you found {you.sum()}, code found {found.sum()}")
    print("  both:", (you & found).sum())
    print("  only code:", (found & ~you).sum())
    print("  only you:", (you & ~found).sum())
    for row in labels.index[you != found]:
        print("  check spreadsheet row", row + 2)