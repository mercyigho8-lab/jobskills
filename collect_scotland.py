import json
import os
import time
from datetime import date

import requests
from dotenv import load_dotenv

load_dotenv()
jobs = {}

for search in ["data analyst", "data scientist"]:
    for page in range(1, 5):
        response = requests.get(
            f"https://api.adzuna.com/v1/api/jobs/gb/search/{page}",
            params={
                "app_id": os.getenv("ADZUNA_APP_ID"),
                "app_key": os.getenv("ADZUNA_APP_KEY"),
                "what": search,
                "location0": "UK",
                "location1": "Scotland",
                "results_per_page": 50,
                "content-type": "application/json",
            },
            timeout=30,
        )
        print(search, "page", page, "status:", response.status_code)
        if not response.ok:
            break
        results = response.json()["results"]
        for job in results:
            jobs[job["id"]] = job
        time.sleep(3)
        if len(results) < 50:  # that was the last page
            break

if not jobs:
    raise SystemExit("No adverts collected, so nothing was saved.")

os.makedirs("data", exist_ok=True)
filename = f"data/scotland_adverts_{date.today()}.json"
with open(filename, "w", encoding="utf-8") as file:
    json.dump({"results": list(jobs.values())}, file, indent=2)

print("Saved", len(jobs), "Scottish adverts to", filename)