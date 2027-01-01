# Job Skills

Which skills do UK data analyst and data scientist adverts mention?

## Results (Adzuna API, collected 31 December 2026)
*Earlier analysis: reposts were matched on title and company only. The current code also uses location, so its counts differ.*

400 adverts collected, 347 after removing reposts.

| Skill | Adverts | Share |
|---|---|---|
| Python | 30 | 8.6% |
| SQL | 28 | 8.1% |
| Excel | 10 | 2.9% |
| Power BI | 8 | 2.3% |
| R | 5 | 1.4% |
| Tableau | 4 | 1.2% |

![Bar chart of skill mentions](skills.png)

## Limitations

- Adzuna's search results give only the first 500 characters of each description. Skills listed later in an advert are missed, so the percentages are likely underestimates.
- Reposts are matched on title and company, which may remove separate vacancies in different locations.
- Spot-checking showed cut-off words being counted as "R". I fixed the pattern, which may also miss a real mention.
- Results are a snapshot of two search terms, using the first 4 pages of each.
- Hand check of 50 adverts: precision, recall and F1 were 1.00 for all six skills after I corrected my own labelling slips. Each skill appeared in only 1 to 6 of the 50 adverts (Power BI, Tableau and R once each), so the scores are indicative only. The matching

## Scotland vs the rest of the UK (collected 31 December 2026 and 1 January 2027)

146 Scottish adverts and 368 from the rest of the UK.

**Finding:** In these advert previews, Python and SQL were mentioned less often in Scotland than in the rest of the UK: Python in 4.1% of Scottish adverts against 8.2% elsewhere, and SQL in 1.4% against 7.6%. The Scottish figures rest on only 6 and 2 adverts, so treat this as an early pattern, not proof that Scottish employers ask for these skills less.

![Dashboard comparing Scotland with the rest of the UK](dashboard.png)

**Reading this comparison**

- Group sizes reflect how the adverts were collected (separate searches, with page limits), not the size of each job market.
- Skills are compared as percentages of adverts in each group.
- Small gaps may be chance: in the Scottish group, one advert is about 0.7 percentage points.
- Some adverts give no region, so a few Scottish ones may be counted in the rest of the UK.

## Future work
- With permitted access to full adverts, check how often skills first appear after the opening 500 characters.
- Collect adverts weekly to explore the question: how does the share of data adverts mentioning each skill change over time?

## How to run

1. `pip install -r requirements.txt`
2. Add `ADZUNA_APP_ID` and `ADZUNA_APP_KEY` to a `.env` file.
3. `python collect_adverts.py`
4. `python collect_scotland.py`
5. `python store.py`
6. `python match_skills.py`
7. `python -m streamlit run app.py`

