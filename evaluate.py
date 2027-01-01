import sqlite3

import pandas as pd

skills = ["Python", "SQL", "Excel", "Power BI", "Tableau", "R"]

labels = pd.read_csv("data/labels.csv", encoding="utf-8-sig",
                     encoding_errors="replace")
# Use only the adverts you actually labelled
labels = labels.dropna(subset=["id"] + skills)
ids = labels["id"].astype("int64").astype(str)

connection = sqlite3.connect("data/jobs.db")
df = pd.read_sql("SELECT * FROM job_skills", connection)
connection.close()
code = df.set_index("id").loc[ids]

def ratio(top, bottom):
    return "n/a" if bottom == 0 else f"{top / bottom:.2f}"

print("Adverts labelled:", len(labels))
for skill in skills:
    you = labels[skill].to_numpy() == 1
    found = (code[skill] == "yes").to_numpy()
    tp = (you & found).sum()
    fp = (~you & found).sum()
    fn = (you & ~found).sum()
    tn = (~you & ~found).sum()
    precision = ratio(tp, tp + fp)
    recall = ratio(tp, tp + fn)
    f1 = ratio(2 * tp, 2 * tp + fp + fn)
    print(f"\n{skill}: labelled yes = {you.sum()}")
    print(f"  true positive {tp}, false positive {fp}, "
          f"false negative {fn}, true negative {tn}")
    print(f"  precision {precision}, recall {recall}, F1 {f1}")