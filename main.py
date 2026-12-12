import os
ENTRY = "★★★★☆ He counts my treats like a pharmacist, "
ENTRY += "then drops pizza crust and calls it gravity; "
ENTRY += "I respect the loophole."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
open(os.path.join(out, "entry.txt"), "w", encoding="utf-8").write(ENTRY)
print(ENTRY)
