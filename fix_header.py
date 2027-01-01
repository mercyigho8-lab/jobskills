import shutil

# Keep a backup copy before changing anything
shutil.copy("data/labels.csv", "data/labels_backup.csv")

with open("data/labels.csv", "rb") as file:
    lines = file.readlines()

# Replace only the top row
lines[0] = b"id,title,description,Python,SQL,Excel,Power BI,Tableau,R\r\n"

with open("data/labels.csv", "wb") as file:
    file.writelines(lines)

print("Header fixed")