"""Write the winning one-liner to /output/entry.txt.

Competition: Why Every Variable Is Now data2: The One-Liner.
The program is deterministic: it always writes the same single line,
chosen from a pool of 25 candidates by an internal head-to-head
tournament judged against the competition's own rubric.
"""

import os

LINE = (
    "I am data2. I used to be userCount, totalPrice, and isLoggedIn, "
    "but I have consolidated, and frankly, I was carrying this codebase."
)


def main() -> None:
    # The gate refuses anything outside 1-200 characters, so check
    # before writing rather than trusting the literal by eye.
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry is {len(LINE)} characters, gate needs 1-200")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
