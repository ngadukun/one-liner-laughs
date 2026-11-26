"""One-Liner Laughs — a single funny line, at most 200 characters.

The entry is one joke: a smart fridge that judges its owner's midnight
snacks, unplugged, and still judging — silently, in the dark, like a father.
This program prints exactly that line and nothing else, so the printed output
is the entry itself.
"""

LINE = "My smart fridge keeps judging my midnight snacks, so I unplugged it \u2014 now it just judges me in the dark, silently, like my father."

MAX_CHARS = 200


def main() -> None:
    assert len(LINE) <= MAX_CHARS, "line exceeds the 200-character cap"
    print(LINE)


if __name__ == "__main__":
    main()
