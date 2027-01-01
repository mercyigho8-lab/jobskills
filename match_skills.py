import re
import sqlite3

import matplotlib.pyplot as plt
import pandas as pd

from skills import PATTERNS as patterns

connection = sqlite3.connect("data/jobs.db")
df = pd.read_sql("SELECT * FROM jobs", connection)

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

share = (df[list(patterns)] == "yes").mean() * 100
share.sort_values(ascending=False).plot(kind="bar")
plt.title("Skills in data analyst and data scientist advert previews")
plt.ylabel("% of adverts")
plt.tight_layout()
plt.savefig("skills.png")