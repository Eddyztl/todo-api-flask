from pathlib import Path
p = Path("note.txt")
with p.open("a",encoding="utf-8") as f:
    f.write("这是我今天的笔记")