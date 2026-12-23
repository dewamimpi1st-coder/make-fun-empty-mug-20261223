"""Empty Mug, 3 PM: one text, at most 160 characters.

Writes the mug's afternoon-refill text to /output/entry.txt, the file the
make.fun gate reads. The text is fixed, so every run is identical.
"""

import os

TEXT = (
    "3 PM report: still empty, still on your desk, and the sink sponge "
    "just asked if I'm 'doing okay.' I am not. Coffee would fix my "
    "whole personality."
)

MAX_CHARS = 160


def output_path():
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "output", "entry.txt")


def checked_text():
    text = " ".join(TEXT.split())
    if len(text) == 0:
        raise SystemExit("entry text is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry text is {len(text)} characters, over {MAX_CHARS}")
    return text


def main():
    text = checked_text()
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    print(text)
    print(f"({len(text)} characters -> {path})")


if __name__ == "__main__":
    main()
