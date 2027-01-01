import re
import sqlite3

import pandas as pd

connection = sqlite3.connect("data/jobs.db")
df = pd.read_sql("SELECT * FROM job_skills", connection)
connection.close()

# The same patterns as match_skills.py
patterns = {
    "Excel": r"\bExcel\b",
    "R": r"(?<![\w&])R(?![\w&'’-])",
}

for skill, pattern in patterns.items():
    print(f"\n--- {skill} ---")
    for _, job in df[df[skill] == "yes"].iterrows():
        text = job["title"] + " " + job["description"]
        match = re.search(pattern, text, flags=re.IGNORECASE)
        start = max(match.start() - 40, 0)
        print(text[start:match.end() + 40])