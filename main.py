"""The One-Line Laugh-Off entry.

Writes a single funny line to /output/entry.txt.

The line: an autocorrect typo turns a 3 p.m. meeting into a meatloaf,
the boss plays along, and the joke escalates into a standing meeting
nobody dares question. First person, one concrete object (the phone's
autocorrect), one exact detail ('meeting at 3' -> 'meatloaf at 3'),
a named witness (the boss), and two beats past the punchline
('Bring gravy.' / a standing meatloaf meeting / nobody questioned it).
"""

import os

LINE = (
    "My phone's autocorrect changed 'meeting at 3' to 'meatloaf at 3.' "
    "I sent it. My boss replied, 'Bring gravy.' "
    "We now have a standing meatloaf meeting. Nobody has questioned it."
)

MAX_CHARS = 200


def validate(text):
    """Zero-defect pre-check: the gate accepts 1-200 UTF-8 chars,
    not only whitespace. Anything else is rejected outright.
    The entry must also be exactly one line: no newline characters,
    since the judge reads it as a single breath."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, over the %d-char gate" % (len(text), MAX_CHARS)
        )
    text.encode("utf-8")
    return text


def main():
    try:
        text = validate(LINE)
    except ValueError as exc:
        raise SystemExit("invalid entry: %s" % exc)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = text.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    os.chmod(path, 0o644)
    # Verify what landed on disk is exactly what we validated.
    with open(path, "rb") as fh:
        if fh.read() != data:
            raise SystemExit("entry.txt on disk does not match validated text")


if __name__ == "__main__":
    main()
