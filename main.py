import os

LINE = "I have stopped leaning toward the light. The light knows where I live; if it wanted me, it would visit."

line = " ".join(LINE.split())
assert 1 <= len(line) <= 160
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
