"""Write the bus's one-sentence excuse to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry, I saw you waving, but the satnav had just said "
    "'continue straight' in her calmest voice, and after nine years "
    "and 40,000 miles I still don't argue with her in front of passengers."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
