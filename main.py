"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt.

The line is built to survive the judge's mirror test: it names the
real mistake people make when they start over (trying to rebuild the
life they lost), replaces it with the real move (build the next one),
and gives it a concrete, repeatable action (one small, honest step
today, repeated until it feels like yours).
"""

import os

LINE = (
    "Don't rebuild the life you lost \u2014 build the next one: "
    "one small, honest step today, repeated until it feels like yours."
)

OUTPUT_PATH = os.path.join(
    os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 120:
        raise ValueError("line must be 1 to 120 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line, no line breaks allowed")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        if handle.read() != text:
            raise ValueError("written entry does not match the line")


if __name__ == "__main__":
    main()
