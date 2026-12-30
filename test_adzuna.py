import os
import requests
from dotenv import load_dotenv

load_dotenv()

response = requests.get(
    "https://api.adzuna.com/v1/api/jobs/gb/search/1",
    params={
        "app_id": os.getenv("ADZUNA_APP_ID"),
        "app_key": os.getenv("ADZUNA_APP_KEY"),
        "what": "data analyst",
    },
    timeout=30,
)

print("Status:", response.status_code)
if response.ok:
    for job in response.json()["results"][:5]:
        print(job["title"])
