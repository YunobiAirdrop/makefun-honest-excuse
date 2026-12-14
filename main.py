"""Writes one honest excuse to /output/entry.txt (1-280 chars)."""
import os

# v2 revision: the Finance-call draft confessed a fear but left the work's
# existence vague, weakening judge criterion 1 (boss might accept it).
# This version keeps the small honest confession, but the report was done
# before the deadline; the countable collateral is the 23-item grocery
# list actually sent, and the twist is an apology longer than the report.
LINE = (
    "Sorry, Dan — I finished it at 4:52 for the 5:00 deadline, attached "
    "my 23-item grocery list instead, noticed at 5:31, and spent 19 "
    "minutes drafting an apology longer than the report. Both attached now."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
