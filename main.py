import os

# Revised: sharper punchline — the thumbs were never notified.
# One excuse sentence, at most 200 characters.
LINE = "Sorry — I typed the perfect reply in my head, admired it, and my brain stamped it Sent before my thumbs were even notified."

assert 1 <= len(LINE) <= 200, len(LINE)
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
print(len(LINE))
