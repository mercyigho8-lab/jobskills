import glob
import json
import re

import pandas as pd
import plotly.express as px
import streamlit as st

PATTERNS = {
    "Python": r"\bPython\b",
    "SQL": r"\bSQL\b",
    "Excel": r"\bExcel\b",
    "Power BI": r"\bPower\s?BI\b",
    "Tableau": r"\bTableau\b",
    "R": r"(?<![\w&])R(?![\w&'’…-])",
}

# Open the newest file that matches a name pattern
def load(pattern):
    latest = sorted(glob.glob(pattern))[-1]
    with open(latest, encoding="utf-8") as file:
        jobs = json.load(file)["results"]
    return pd.DataFrame([{
        "id": j["id"],
        "title": j["title"],
        "company": j.get("company", {}).get("display_name", ""),
        "location": j.get("location", {}).get("display_name", ""),
        "area": j.get("location", {}).get("area", []),
        "salary": j.get("salary_min"),
        "estimated": str(j.get("salary_is_predicted", "")) == "1",
        "description": j["description"],
    } for j in jobs])

scotland = load("data/scotland_adverts_*.json")
uk = load("data/all_adverts_*.json")

# Keep Scottish adverts out of the "rest of UK" group
in_scotland = uk["area"].map(lambda a: "Scotland" in a) | uk["id"].isin(scotland["id"])
scotland["group"] = "Scotland"
rest = uk[~in_scotland].assign(group="Rest of UK")

df = pd.concat([scotland, rest])
df = df.drop_duplicates(subset=["title", "company", "location"])

text = df["title"] + " " + df["description"]
for skill, pattern in PATTERNS.items():
    df[skill] = text.str.contains(pattern, flags=re.IGNORECASE)

# The page
st.title("UK data jobs: Scotland vs the rest")
role = st.selectbox("Role", ["All", "Analyst", "Scientist"])
if role != "All":
    df = df[df["title"].str.contains(role, case=False)]

st.subheader("Adverts in each group")
st.write(df["group"].value_counts())

st.subheader("Skills mentioned (% of adverts)")
share = df.groupby("group")[list(PATTERNS)].mean() * 100
chart = share.T.reset_index().melt(id_vars="index", var_name="group", value_name="percent")
st.plotly_chart(px.bar(chart, x="index", y="percent", color="group",
                       barmode="group", labels={"index": "skill"}))

st.subheader("Advertised minimum salary")
paid = df[df["salary"].notna() & ~df["estimated"]]
st.write(paid.groupby("group")["salary"].agg(["count", "median"]))

st.caption("Descriptions are cut off at 500 characters. Estimated salaries are excluded. "
           "The two groups were collected with separate searches.")


st.subheader("Skills gap")
mine = st.multiselect("Skills you already have", list(PATTERNS))
place = st.radio("Where do you want to work?", ["Scotland", "Rest of UK"])

missing = [skill for skill in PATTERNS if skill not in mine]
if missing:
    gap = df[df["group"] == place][missing].mean() * 100
    st.write("Skills you haven't ticked, by % of adverts mentioning them")
    st.dataframe(gap.round(1).sort_values(ascending=False).rename("% of adverts"))
else:
    st.success("You've ticked all six skills.")

st.caption("A guide only: adverts are cut off, and a mention doesn't mean a skill is required.")