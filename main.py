import os

LINE = "I have stopped leaning toward the light. The light knows where I live; if it wanted me, it would visit."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
