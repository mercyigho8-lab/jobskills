import os
import time

import requests
from dotenv import load_dotenv

load_dotenv()
base = {
    "app_id": os.getenv("ADZUNA_APP_ID"),
    "app_key": os.getenv("ADZUNA_APP_KEY"),
    "what": "data analyst",
}
print("Keys found:", bool(base["app_id"]), bool(base["app_key"]))

tests = {
    "no location": {},
    "where": {"where": "Scotland"},
    "location0 and 1": {"location0": "UK", "location1": "Scotland"},
}

for name, extra in tests.items():
    response = requests.get(
        "https://api.adzuna.com/v1/api/jobs/gb/search/1",
        params={**base, **extra},
        timeout=30,
    )
    print(name, "->", response.status_code)
    if response.ok:
        print("   adverts available:", response.json().get("count"))
    time.sleep(3)