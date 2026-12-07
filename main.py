"""Cat's honest review: write the one-line entry to /output/entry.txt."""

import os

LINE = (
    "Food: fine. Doors: locked, unforgivable. "
    "Laptop: mine now. Three stars \u2014 trainable human, "
    "would nap on again."
)


def main() -> None:
    # Gate: the entry must be 1-120 characters of non-whitespace text.
    assert 1 <= len(LINE) <= 120, f"entry is {len(LINE)} chars"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
