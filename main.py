#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say - make.fun entry.

Writes one line (84 characters) to /output/entry.txt and prints the path.
Python 3 stdlib only. No network, no randomness, deterministic.
"""

LINE = "I autocorrected 'I do' to 'I don't' at your wedding. The priest noticed. So did she."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate guards: the sealed scorer requires UTF-8 text of 1-200 chars,
    # not only whitespace. Fail loudly instead of writing an invalid entry.
    encoded = LINE.encode("utf-8")
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 characters, got {len(LINE)}"
    assert LINE.strip(), "line must not be only whitespace"
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    written = open(OUTPUT_PATH, "rb").read()
    assert written == encoded, "written file does not match the line"
    print(OUTPUT_PATH)


if __name__ == "__main__":
    main()
