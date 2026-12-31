import json
import os
import time
from datetime import date

import requests
from dotenv import load_dotenv

load_dotenv()
jobs = {}

# Outer loop: each job title. Inner loop: pages 1 to 4.
for search in ["data analyst", "data scientist"]:
    for page in range(1, 5):
        response = requests.get(
            f"https://api.adzuna.com/v1/api/jobs/gb/search/{page}",
            params={
                "app_id": os.getenv("ADZUNA_APP_ID"),
                "app_key": os.getenv("ADZUNA_APP_KEY"),
                "what": search,
                "results_per_page": 50,
                "content-type": "application/json",
            },
            timeout=30,
        )
        print(search, "page", page, "status:", response.status_code)
        if not response.ok:
            break

        # Using the advert ID as the label keeps one copy of each
        for job in response.json()["results"]:
            jobs[job["id"]] = job

        time.sleep(3)  # pause between requests

if not jobs:
    raise SystemExit("No adverts collected, so nothing was saved.")

os.makedirs("data", exist_ok=True)
filename = f"data/all_adverts_{date.today()}.json"
with open(filename, "w", encoding="utf-8") as file:
    json.dump({"results": list(jobs.values())}, file, indent=2)

print("Saved", len(jobs), "adverts to", filename)