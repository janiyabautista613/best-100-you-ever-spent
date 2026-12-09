"""Best $100 ever spent, in one line.

Writes the line to MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt,
or ./output/entry.txt as a fallback.
"""

import os

LINE = (
    "$100 on a second-hand road bike with a squeaky chain: "
    "6,400 km of commuting, $1,900 in bus fares never paid — "
    "the squeak is still there, the fare is not."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
