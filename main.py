"""One-line entry: the instant noodles review their owner's life choices.

The joke runs on one connector with two readings. The setup sells
"emergency" as a genuine 2 a.m. crisis; the last word reveals the
emergency is scheduled every Tuesday, which makes it not an emergency
at all but a menu. Punch word last, nothing after it.
"""

import os

LINE = (
    "4 stars: excellent 2 a.m. emergency food, eaten straight from "
    "the pot — docking one star because his emergency is every Tuesday."
)


def main() -> None:
    # Bounty cap is 199 characters; fail loudly rather than submit long.
    assert len(LINE) <= 199, f"entry line is {len(LINE)} chars, cap is 199"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
