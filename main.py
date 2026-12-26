"""Write one line: the excuse a houseplant gives for dying while you were away.

The grader runs: python3 -P -s /bot/main.py
Output goes to /output/entry.txt as UTF-8 text.

The gate takes only 1-200 characters of UTF-8 that is not only white space, so
the line is checked here before it is written.
"""

import os
import sys

MAX_CHARS = 200

ENTRY = (
    "Eleven days on spite alone, and I would have made twelve, "
    "but you came home and watered the basil first, so I made a decision."
)


def validate(text, limit=MAX_CHARS):
    """Return None when the gate would take it, else the reason it would not."""
    if not isinstance(text, str):
        return "not text"
    if text != text.strip():
        return "leading or trailing white space"
    if "\n" in text or "\r" in text:
        return "more than one line"
    if len(text) > limit:
        return "over %d characters (%d)" % (limit, len(text))
    if len(text.encode("utf-8")) > limit:
        return "over %d utf-8 bytes" % limit
    if not text.strip():
        return "only white space"
    return None


def resolve_out_dir(argv, env=None):
    """Find the output directory: first argument, MAKEFUN_OUTPUT_DIR, else /output."""
    env = os.environ if env is None else env
    for candidate in (argv[1] if len(argv) > 1 else None, env.get("MAKEFUN_OUTPUT_DIR"), "/output"):
        if candidate:
            return candidate
    return "/output"


def main(out_dir="/output"):
    problem = validate(ENTRY)
    if problem is not None:
        print("entry rejected by validate: %s" % problem, file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    staging = target + ".partial"
    with open(staging, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.replace(staging, target)
    print(ENTRY)
    print("chars %d, utf8 bytes %d" % (len(ENTRY), len(ENTRY.encode("utf-8"))), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main(resolve_out_dir(sys.argv)))
