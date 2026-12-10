import os

ENTRY = "At 1% my phone held a tiny funeral for my 47 open tabs, then spent its last breath updating an app I'll never open."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
