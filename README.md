# Job Skills

Which skills do data analyst job adverts mention? This project collects UK adverts from the Adzuna API and counts them.

## Results (collected 31 December 2026)

183 adverts after removing duplicates.

| Skill | Adverts | Share |
|---|---|---|
| SQL | 20 | 10.9% |
| Python | 11 | 6.0% |
| Excel | 10 | 5.5% |
| Power BI | 7 | 3.8% |
| Tableau | 2 | 1.1% |

![Bar chart of skill mentions](skills.png)

## Limitations

- Descriptions are cut off at 500 characters, so skills are likely undercounted.
- One search term ("data analyst") on one date.
- Simple word matching: "Excel" can also match the verb.

## How to run

1. Install packages: `pip install -r requirements.txt`
2. Add your Adzuna keys to a `.env` file as `ADZUNA_APP_ID` and `ADZUNA_APP_KEY`.
3. Run `python collect_adverts.py`
4. In `analyse.py`, set the filename to the one just created, then run `python analyse.py`