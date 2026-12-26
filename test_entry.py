"""Independent check: the written file is exactly what the gate would take."""

import os
import subprocess
import sys
import tempfile
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))


def reference_ok(data):
    """A second, independent statement of the gate's rule over raw bytes."""
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return False, "not utf-8"
    if len(data) > 200 or len(text) > 200:
        return False, "too long"
    if len(text) < 1:
        return False, "empty"
    if text.strip() == "":
        return False, "only white space"
    for ch in text:
        if unicodedata.category(ch) in ("Cc", "Cs") and ch not in "\t":
            return False, "control character"
    return True, text


def main():
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "out")
        run = subprocess.run(
            [sys.executable, "-P", "-s", os.path.join(HERE, "main.py"), out],
            capture_output=True,
            timeout=60,
        )
        assert run.returncode == 0, run.stderr
        path = os.path.join(out, "entry.txt")
        with open(path, "rb") as fh:
            data = fh.read()
        ok, detail = reference_ok(data)
        assert ok, detail
        print("valid: %d chars, %d bytes" % (len(detail), len(data)))
        print(detail)
        assert data.rstrip(b"\n") == data, "trailing newline written"


if __name__ == "__main__":
    main()
