"""Text From Dad: write one dad text reply to /output/entry.txt."""

import os

LINE = (
    "Sorry about the breakup. Swinging by Saturday to fix the "
    "wobbly porch step. Bringing the good drill. "
    "We don't have to talk about it. Checking your oil too."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
