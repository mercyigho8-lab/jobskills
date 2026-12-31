import os
from dotenv import load_dotenv

load_dotenv(override=True)

for name in ["ADZUNA_APP_ID", "ADZUNA_APP_KEY"]:
    value = os.getenv(name)
    if value:
        print(name, "has", len(value), "characters")
    else:
        print(name, "is missing")