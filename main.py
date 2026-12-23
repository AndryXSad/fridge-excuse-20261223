"""The 2 AM Fridge Excuse: one line, under 15 words, from the fridge itself.

The joke is built from three beats a smart fridge would actually report:
a timestamped inventory, the one useless thing every fridge keeps
(baking soda), and the fridge's own guilt -- then a 2019 pickle, the
last witness, judging both the fridge and the human who opened the door.
"""

import os

LINE = "2 AM inventory: baking soda, my shame, and a 2019 pickle judging us both."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
