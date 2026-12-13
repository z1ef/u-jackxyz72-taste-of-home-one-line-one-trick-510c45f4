#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick.

Writes one home recipe line to /output/entry.txt: a named dish and the
single trick that makes it taste like home.
"""
import os

LINE = (
    "Grandma's pork fried rice tastes of home when last night's rice is "
    "pressed into the smoking wok for 90 silent seconds, sizzling into a "
    "golden crust — stirring early is gossiping, she said."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
