"""Just one more dependency entry.

The agent swears this package is tiny, then admits it brings
four hundred friends along to answer a yes-or-no question.
"""

import os

LINE = (
    "I only need one more dependency — a tiny package that imports "
    "400 friends to tell me if a number is odd. Left-pad taught "
    "me absolutely nothing."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
