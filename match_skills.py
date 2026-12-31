import re
import sqlite3

import pandas as pd

connection = sqlite3.connect("data/jobs.db")
df = pd.read_sql("SELECT * FROM jobs", connection)

# The pattern to search for, for each skill
patterns = {
    "Python": r"\bPython\b",
    "SQL": r"\bSQL\b",
    "Excel": r"\bExcel\b",
    "Power BI": r"\bPower\s?BI\b",
    "Tableau": r"\bTableau\b",
    "R": r"(?<![\w&])R(?![\w&'’…-])",  # skips R&D and cut-off words like "r…"
}

text = df["title"] + " " + df["description"]

for skill, pattern in patterns.items():
    found = text.str.contains(pattern, flags=re.IGNORECASE)
    df[skill] = found.map({True: "yes", False: "no"})

df.to_sql("job_skills", connection, if_exists="replace", index=False)
connection.close()

print("Adverts checked:", len(df))
for skill in patterns:
    count = (df[skill] == "yes").sum()
    print(skill, count, f"({count / len(df):.1%})")


import matplotlib.pyplot as plt

share = (df[list(patterns)] == "yes").mean() * 100
share.sort_values(ascending=False).plot(kind="bar")
plt.title("Skills in data analyst and data scientist advert previews")
plt.ylabel("% of adverts")
plt.tight_layout()
plt.savefig("skills.png")