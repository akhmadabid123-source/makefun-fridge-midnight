"""The Fridge at Midnight: the slot machine that never pays pizza.

One sentence (248 of the 280-character gate), written deterministically
to /output/entry.txt on every run.
"""

import os  # only for creating /output

LINE = (
    "At midnight I open the fridge like it's a slot machine, pull the "
    "light, and win the same three condiments, half a lemon, and a "
    "yogurt judging me since Tuesday — yet I stand there in my "
    "underwear waiting for the bonus round to reveal leftover pizza."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
