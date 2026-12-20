# Toddler negotiation, one line only.
import os

LINE = "Deal: I wear pajamas now, you pretend it's morning and make two tiny pancakes."
LIMIT = 120


def main() -> None:
    if "\n" in LINE:
        raise ValueError("entry must stay on a single line")
    if not 1 <= len(LINE) <= LIMIT:
        raise ValueError(f"entry length {len(LINE)} outside 1..{LIMIT}")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")

    print(f"wrote {len(LINE)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
