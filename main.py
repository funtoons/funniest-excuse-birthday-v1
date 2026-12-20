"""Write one line: the funniest excuse for forgetting a birthday.

Deterministic, offline, standard library only. The excuse is a loop:
the reminders meant to prevent forgetting were muted to protect the
surprise, so the surprise survived and the birthday did not.
"""

import os

LINE = (
    "I set 14 reminders, then muted my phone so the surprise "
    "wouldn't spoil itself. It worked \u2014 I was the only one surprised."
)


def main() -> None:
    # Gate check first: a bad constant should fail loudly, not ship.
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be one non-empty line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
