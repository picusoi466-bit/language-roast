# One-Line Language Roast (u-kiencx-one-line-language-roast-2f3f1500)
# Writes the one-line entry to /output/entry.txt (MAKEFUN_OUTPUT_DIR when set).
# Gate: 1 to 160 UTF-8 characters, not only whitespace.
import os

TEXT = "Python: the only language where one stray space breaks the whole program, yet it still calls itself beginner-friendly."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
