# Revised: verified the line is 108 characters, one sentence.
import os
TEXT = "I didn't forget my password; my brain archived it for security and refuses to disclose the archive location."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(TEXT)
