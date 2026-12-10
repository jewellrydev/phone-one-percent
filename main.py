import os

ENTRY = "At 1% my phone didn't die — it held a tiny funeral for my 47 open tabs, then used its last breath to update an app I'll never open."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
