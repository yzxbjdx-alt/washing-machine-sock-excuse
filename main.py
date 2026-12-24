"""Washing machine one-line excuse entry."""

import os

ENTRY = (
    "Marta, I ate your striped sock on Delicates. You'd left 37 coins "
    "and a bra wire in my drum; the wire's in the drain now, telling "
    "the plumber everything."
)


def validate(entry):
    """Gate check: one line, at most 160 chars, addressed to Marta."""
    if "\n" in entry or len(entry) > 160:
        raise ValueError(f"entry must be one line of <=160 chars, got {len(entry)}")
    if not entry.startswith("Marta,"):
        raise ValueError("entry must name its recipient")
    return entry


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
