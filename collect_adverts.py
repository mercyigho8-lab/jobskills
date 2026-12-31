import json
import os
import time
from datetime import date

import requests
from dotenv import load_dotenv

load_dotenv()
jobs = {}

# Ask for pages 1, 2, 3 and 4
for page in range(1, 5):
    response = requests.get(
        f"https://api.adzuna.com/v1/api/jobs/gb/search/{page}",
        params={
            "app_id": os.getenv("ADZUNA_APP_ID"),
            "app_key": os.getenv("ADZUNA_APP_KEY"),
            "what": "data analyst",
            "results_per_page": 50,
            "content-type": "application/json",
        },
        timeout=30,
    )
    print("Page", page, "status:", response.status_code)
    if not response.ok:
        break

    # Storing by ID means the same advert is only kept once
    for job in response.json()["results"]:
        jobs[job["id"]] = job

    time.sleep(3)  # pause so we don't ask too quickly

if not jobs:
    raise SystemExit("No adverts collected, so nothing was saved.")

os.makedirs("data", exist_ok=True)
filename = f"data/all_adverts_{date.today()}.json"
with open(filename, "w", encoding="utf-8") as file:
    json.dump({"results": list(jobs.values())}, file, indent=2)

print("Saved", len(jobs), "adverts to", filename)