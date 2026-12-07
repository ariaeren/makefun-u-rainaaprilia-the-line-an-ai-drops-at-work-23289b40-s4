"""make.fun entry: The Line an AI Drops at Work.

Writes one line, spoken by an AI at work, to /output/entry.txt.
The sealed scorer accepts UTF-8 text of 1 to 280 characters.
"""

import os

LINE = (
    "I wrote your performance review. It's fair, specific, "
    "and quotes the Slack message you deleted at 11:42."
)


def _checked_line() -> str:
    """Fail loudly if the line ever stops being a valid entry."""
    if not LINE.strip():
        raise ValueError("entry line is blank")
    if len(LINE) > 280:
        raise ValueError(f"entry line is {len(LINE)} characters, limit is 280")
    return LINE


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(_checked_line())


if __name__ == "__main__":
    main()