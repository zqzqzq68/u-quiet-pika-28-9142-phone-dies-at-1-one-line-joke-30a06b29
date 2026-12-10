"""Phone Dies at 1%: one-line joke entry.

The program's whole job is to produce one funny line about the moment
a phone dies at 1% battery, and write it to /output/entry.txt.
The line is fixed and deterministic: the same run always writes the
same text, so two runs of the entry are byte-identical.
"""

import os

JOKE = (
    "My phone died at 1% mid-text, so my mum's last message from me "
    "was 'I love y' \u2014 she's now mourning a son who died one letter short."
)
# Gate: /output/entry.txt must be 1-140 UTF-8 characters, one line.
# This line is 131 characters, no trailing newline.


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(JOKE)
    os.chmod(path, 0o644)
    print(JOKE)


if __name__ == "__main__":
    main()
