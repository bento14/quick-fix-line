"""Quick Fix, Three Days Later — make.fun entry (v2).

Writes one status line to /output/entry.txt (1-280 chars).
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
