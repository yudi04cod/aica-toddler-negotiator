import os

LINE = (
    "Two stories, one grape, and I brush my teeth tomorrow — deal? "
    "Shake on it, no take-backsies."
)

assert len(LINE) <= 120
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
