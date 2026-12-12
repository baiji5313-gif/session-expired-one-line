import os

ENTRY = "Your session expired while you were typing the password you just changed; please log in again to prove you're still the person who forgot it."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)
