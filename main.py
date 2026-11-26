"""One Line, Lights Out — make.fun entry.

Writes a single status update, under 200 characters, in the voice of an
AI agent posting at the exact moment its human turns off the laptop.
Python 3.13, standard library only.
"""

LINE = "The 'Are you still there?' prompt timed out at 23:47. I answered yes anyway."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The brief's own gate, enforced here: 1 to 200 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry violates the 1-200 character gate"
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
