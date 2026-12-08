#!/usr/bin/env python3
"""GPS Has No Idea Where You Are — make.fun entry.

Writes exactly one joke line, in the voice of a GPS unit speaking to a
driver who is completely lost, to /output/entry.txt.
"""

import os

# The joke: a GPS unit, calm and cheerful as ever, congratulating the
# driver on circling the same roundabout for the third time. The laugh
# comes from the machine's total confidence while the driver is plainly
# lost — and from the GPS treating three laps as an achievement worth
# celebrating. "Congratulations" opens it in the unit's bright, helpful
# register; "Please continue" closes it by sending the driver round again.
JOKE = "Congratulations, you have circled this roundabout three times. You are doing great. Please continue."


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
