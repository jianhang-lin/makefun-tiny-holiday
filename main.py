#!/usr/bin/env python3
"""Write this entry's one line to /output/entry.txt and print it."""
import os

ENTRY = 'Odd Sock Amnesty Day: wear your mismatched socks on purpose today and thank the first person who notices for seeing the real you.'


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "entry must fit the one-line cap"
    assert ENTRY == ENTRY.strip() and "\n" not in ENTRY, "entry stays one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
