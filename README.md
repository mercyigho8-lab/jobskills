# Job Skills

Which skills do UK data analyst and data scientist adverts mention?

## Results (Adzuna API, collected 31 December 2026)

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

- Descriptions are cut off at 500 characters, so skills are likely undercounted.
- Reposts are matched on title and company, which may remove separate vacancies in different locations.
- Spot-checking showed cut-off words being counted as "R". I fixed the pattern, which may also miss a real mention.
- Results are a snapshot of two search terms, using the first 4 pages of each.

## How to run

1. `pip install -r requirements.txt`
2. Add `ADZUNA_APP_ID` and `ADZUNA_APP_KEY` to a `.env` file.
3. `python collect_adverts.py`
4. `python store.py`
5. `python match_skills.py`