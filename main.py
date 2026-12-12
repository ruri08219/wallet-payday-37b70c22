"""Wallet-voiced one-liner for the day after payday, for make.fun.

Writes the single entry line to /output/entry.txt.
Gate: /output/entry.txt, 1-200 chars, one line.
"""

import os

LINE = (
    "At 9 a.m. I held $318; by 2 a.m., a $95 Steam sale, my sister's "
    "$200 'quick loan,' and $23 fried chicken left me guarding a "
    "loyalty card and optimism."
)


def main() -> None:
    # Gate guard: one line, 1-200 characters, no newline.
    assert 1 <= len(LINE) <= 200, f"entry must be 1-200 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
