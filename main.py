import os

ENTRY = "I left early, then a neighbor asked me to hold a ladder for ten seconds, forty minutes ago."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")



