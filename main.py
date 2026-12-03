import os

ENTRY = "I finished the whole month budget overnight. It is 4 a.m., the budget is gone, and I regret nothing. Sorry."

assert ENTRY.strip() and len(ENTRY) <= 140 and len(ENTRY.split()) <= 20, "entry fails the gate"

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
