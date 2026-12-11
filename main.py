"""One Line: The Moon's Review of Earth.

Writes a single line, in the voice of the Moon reviewing Earth,
to /output/entry.txt.
"""

LINE = (
    "Four billion years pulling your tides, and the best you managed "
    "was a species that stares back and calls me romantic."
)

MAX_CHARS = 140
OUT_PATH = "/output/entry.txt"


def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(
            "line must be 1 to 140 characters, got %d" % len(LINE)
        )
    if "\n" in LINE:
        raise ValueError("line must be a single line")
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    import os

    os.chmod(OUT_PATH, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
