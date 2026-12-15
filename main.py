"""Quick Fix, Three Days Later — make.fun entry.

Writes one status line to /output/entry.txt (1-280 chars).
"""
import os

LINE = (
    "Day 3 update: quick fix complete! I corrected one date format, so "
    "we now have our own calendar and everyone's birthday has moved. "
    "Please update your invitations."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
