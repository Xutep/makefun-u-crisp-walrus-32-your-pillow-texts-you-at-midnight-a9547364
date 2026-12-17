"""Write the pillow's midnight text to the judge's output file."""

import os

LINE = (
    "You cried into me about him in March, so no, "
    "I will not be supporting this midnight text to him."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
