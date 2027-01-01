app_id = input("Paste your Application ID: ").strip()
app_key = input("Paste your Application Key: ").strip()

if len(app_id) != 8 or len(app_key) != 32:
    print("Not saved. ID length:", len(app_id), "Key length:", len(app_key))
else:
    with open(".env", "w", encoding="ascii") as file:
        file.write(f"ADZUNA_APP_ID={app_id}\nADZUNA_APP_KEY={app_key}\n")
    print("Saved. Both codes are the right length.")