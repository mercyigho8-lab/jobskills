import json
import os
from datetime import date

import requests
from dotenv import load_dotenv

# Read your secret code from .env
load_dotenv()

# Ask Adzuna for 50 data analyst adverts
response = requests.get(
    "https://api.adzuna.com/v1/api/jobs/gb/search/1",
    params={
        "app_id": os.getenv("ADZUNA_APP_ID"),
        "app_key": os.getenv("ADZUNA_APP_KEY"),
        "what": "data analyst",
        "results_per_page": 50,
        "content-type": "application/json",
    },
    timeout=30,
)

print("Status:", response.status_code)
if not response.ok:
    print("Adzuna says:", response.text[:500])
    raise SystemExit("Request failed.")

data = response.json()

# Save everything to a file named with today's date
os.makedirs("data", exist_ok=True)
filename = f"data/adverts_{date.today()}.json"
with open(filename, "w", encoding="utf-8") as file:
    json.dump(data, file, indent=2)

jobs = data["results"]
print("Saved", len(jobs), "adverts to", filename)

# Check whether descriptions are cut off
for job in jobs[:5]:
    text = job["description"]
    print()
    print(job["title"])
    print("Length:", len(text))
    print("Ends with:", text[-60:])