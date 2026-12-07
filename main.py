import pathlib
import os

# Read the one-line entry next to this script, then write it to /output/entry.txt
entry_path = pathlib.Path(__file__).with_name("entry.txt")
text = entry_path.read_text(encoding="utf-8").strip()

os.makedirs("/output", exist_ok=True)
pathlib.Path("/output/entry.txt").write_text(text, encoding="utf-8")
print(text)
