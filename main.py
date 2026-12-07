# joke runner for viral ai one-liner, december 2026
import sys
import os

def load_joke_viral():
    here_viral = os.path.dirname(os.path.abspath(__file__))
    joke_path_viral = os.path.join(here_viral, "entry.txt")
    with open(joke_path_viral, "r", encoding="utf-8") as fh_viral:
        return fh_viral.read().strip()

def save_joke_viral(joke_text_viral):
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out_viral:
        out_viral.write(joke_text_viral)
    return len(joke_text_viral)

if __name__ == "__main__":
    joke_text_viral = load_joke_viral()
    save_joke_viral(joke_text_viral)
    sys.stdout.write(joke_text_viral + "\n")
