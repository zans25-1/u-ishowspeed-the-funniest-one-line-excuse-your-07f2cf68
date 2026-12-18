#!/usr/bin/env python3
"""Write the umbrella's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "You wedged me, still dripping from the rain, to prop open the café door, "
    "so I stayed put — apparently I'm not rain gear anymore, "
    "I'm furniture with a hook handle."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
