import sqlite3

import pandas as pd

connection = sqlite3.connect("data/jobs.db")
df = pd.read_sql("SELECT * FROM job_skills", connection)
connection.close()

# The same random 50 adverts every time
sample = df.sample(50, random_state=1)[["id", "title", "description"]]
for skill in ["Python", "SQL", "Excel", "Power BI", "Tableau", "R"]:
    sample[skill] = ""

# mode="x" stops it overwriting labels you've already filled in
sample.to_csv("data/labels.csv", index=False, mode="x", encoding="utf-8-sig")
print("Created data/labels.csv")