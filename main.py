"""Write the pillow's midnight text to the judge's output file."""

import os

LINE = (
    "You cried into me about him in March, so no, "
    "I will not be supporting this midnight text to him."
)


def main() -> None:
    # Gate: UTF-8 text, 1-140 characters, ending with a period.
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise ValueError("entry line must be 1-140 non-blank characters")
    if not LINE.endswith("."):
        raise ValueError("entry line must end with a period")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
