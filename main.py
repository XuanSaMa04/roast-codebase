import os

# One-line entry for make.fun: write the entry text to /output/entry.txt
# No trailing newline: the gate counts characters, so write the line exactly.
LINE = "My codebase has so many TODOs, even the comments are leaving comments asking for help"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
