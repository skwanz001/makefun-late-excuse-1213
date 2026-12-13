"""One line: the funniest excuse for being late.

Angle: not traffic, not an alarm clock -- self-sabotage. The help
actually arrived, and panic turned a rescue into a hiding spot.
Specific (a mailbox), absurd (hiding from your own bus), deadpan.
"""

import os

LINE = (
    "The bus driver actually waited for me, so I panicked "
    "and hid behind a mailbox until he left."
)


def main():
    # Gate: one UTF-8 line, 1-200 characters. This line is 92.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
