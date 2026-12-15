"""Quick Fix, Three Days Later — make.fun entry, second version.

Emits the single status line below to /output/entry.txt.
The gate accepts 1-280 UTF-8 chars; this line is 127.
"""
import os

LINE = (
    "Day 3: quick fix complete! I fixed the one failing test by "
    "rewriting the app until the test felt included. All green, no notes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
