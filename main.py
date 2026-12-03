"""One Sentence, One Unpopular Truth — entry program.

Writes a single brutally honest one-sentence truth to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The line is fixed: this competition judges the text itself, so the
program's job is to deliver it byte-exact, validated against the
gate (UTF-8, 1-200 chars, one sentence, not only whitespace).
"""

import os

TRUTH = (
    "I watched Priya from Finance reply-all 9 times this week, "
    "and her 9th email apologized for the first 8, "
    "which is how my 3-person thread became a 214-person meeting."
)


def validate(text):
    """Gate check: 1-200 chars, not only whitespace, one sentence.

    One sentence is the judge's first criterion: a second sentence
    loses to any one-sentence truth, so reject anything with more
    than one terminal period or any other sentence terminator.
    """
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > 200:
        raise ValueError("entry is %d chars, over the 200 cap" % len(text))
    body = text.strip()
    if body.count(".") != 1 or not body.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if any(mark in body for mark in ("?", "!")):
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = validate(TRUTH)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(text.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
