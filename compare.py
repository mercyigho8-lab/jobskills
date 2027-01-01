import re
import sqlite3

import pandas as pd

skills = ["Python", "SQL", "Excel", "Power BI", "Tableau", "R"]

# Your labels: the first 30 adverts
labels = pd.read_csv("data/labels.csv", encoding="utf-8-sig",
                     encoding_errors="replace").head(30)

# The code's answers, in the same order as the labelling sheet
connection = sqlite3.connect("data/jobs.db")
df = pd.read_sql("SELECT * FROM job_skills", connection)
connection.close()
code = df.sample(50, random_state=1).head(30)

# Make sure the rows are the same adverts
def simple(title):
    return re.sub(r"[^a-z0-9]", "", str(title).lower())

if list(labels["title"].map(simple)) != list(code["title"].map(simple)):
    raise SystemExit("The rows don't match. Stop and ask for help.")

if not labels[skills].isin([0, 1]).all().all():
    raise SystemExit("Some cells in rows 2 to 31 aren't 0 or 1.")

for skill in skills:
    you = labels[skill].to_numpy() == 1
    found = (code[skill] == "yes").to_numpy()
    print(f"\n{skill}: you found {you.sum()}, code found {found.sum()}")
    print("  both:", (you & found).sum())
    print("  only code:", (found & ~you).sum())
    print("  only you:", (you & ~found).sum())
    for row in (you != found).nonzero()[0]:
        print("  check spreadsheet row", row + 2)