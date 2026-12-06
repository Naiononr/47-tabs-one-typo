"""47 Tabs, One Typo — make.fun entry for @nai-one.

Writes one line to $OUTPUT_DIR/entry.txt (default ./output):
the funniest reason an AI agent gives for opening 47 browser tabs
to fix a single typo. Deterministic: the line is fixed, so two runs
write byte-identical output, with no trailing newline.
"""

import os

LINE = (
    "I opened 47 tabs to fix one typo because tab 38 is a 2011 forum "
    "post proving the typo is a secret code, and honestly, DAVE makes "
    "a compelling case."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
