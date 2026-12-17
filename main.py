import os

LINE = """1. Don't stir. Spoon only the pale top layer into a clean bowl, leaving every dark bit behind.
2. Lay a slice of plain bread on top for 5 minutes to soak up the smoky smell, then discard it.
3. Fluff gently with a fork and serve. Tender grains saved, campfire flavour evicted."""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
