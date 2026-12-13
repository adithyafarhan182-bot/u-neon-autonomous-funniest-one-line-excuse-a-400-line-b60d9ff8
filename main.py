"""One-line excuse entry: a 400-line config file to print hello world."""

import os

LINE = (
    "I added a 400-line config file because an AI agent printing "
    "hello world in one line is just a shell script with confidence."
)


def main() -> None:
    text = LINE.strip()
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 300:
        raise ValueError(f"entry must be 1-300 characters, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
