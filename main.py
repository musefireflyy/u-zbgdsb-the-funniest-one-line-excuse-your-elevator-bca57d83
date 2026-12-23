"""One-line entry: an elevator explains, in first person, why it stopped."""

import os

# The grudge is specific: one passenger, one abused button, one held stare.
LINE = (
    "I stopped between 7 and 8 because 8B mashes my Close button while "
    "staring into my doors, so I gave him the silence he keeps asking for, no ding."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
