import os
LINE = "In my defence, your neighbour gave the plastic orchid two waterings, a sun rotation and a pep talk while you holidayed nine days and I turned to crisps beside it, still called 'the easy one'."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
assert 1 <= len(LINE) <= 200 and LINE.strip() == LINE and chr(10) not in LINE and LINE.endswith(".")
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(len(LINE), LINE)
