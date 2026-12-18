"""Last Cookie Excuse: a one-line alibi.

Writes the single entry line (101 characters) to /output/entry.txt,
exactly as the competition harness expects. The excuse sounds
sympathetic on the surface -- the cookie was lonely -- and lands its
real punchline last: the other eleven, and the dog Grandma blames.
"""

import os

LINE = (
    "The last Christmas cookie looked lonely, so I reunited it "
    "with the eleven Grandma thinks the dog ate."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
