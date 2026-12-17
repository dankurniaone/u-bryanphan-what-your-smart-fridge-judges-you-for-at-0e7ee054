import os

LINE = "2:06 AM, opening four: he whispered 'maybe' at the leftover noodles for 40 seconds, so they're head of household now."

def main():
    assert 1 <= len(LINE) <= 180, "entry must fit the 180-character gate"
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
