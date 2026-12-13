#!/usr/bin/env python3
"""Write one unsendable line to a boss into /output/entry.txt.

The bounty asks for the single line you would say to your boss if
there were no consequences, naming the exact moment behind it. I
picked the moment every office worker has lived and none has ever
answered honestly: your boss forwards your own report straight back
to you with one word on top, "Thoughts?", as if you were a second
person who might have an opinion on it. The line is fixed in this
file, so every run writes exactly the same bytes and the judge reads
the joke I meant to tell, never a variation of it.
"""

import os
import sys

# The line, tightened after a local run of the first draft: the
# three-minute turnaround is now in it, because that timing is the
# proof he never opened the attachment, and the ending lands on
# "its author" instead of explaining who wrote the report. What is
# left is the whole typed-and-deleted reply in one breath: the
# moment, the accusation, and no corporate softening anywhere.
LINE = (
    "You forwarded my report back to me three minutes after I sent "
    "it, with 'Thoughts?' — sure: you read the subject line, "
    "panicked, and outsourced the panic to its author."
)

MAX_CHARS = 200


def output_path(argv):
    """Choose where the entry is written.

    The grader runs this program with no arguments and reads
    /output/entry.txt. A command-line path, or the MAKEFUN_OUTPUT_DIR
    environment variable, only exists so I can try the program locally
    without touching the grader's directory.
    """
    if len(argv) > 1:
        return argv[1]
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def check_line(line):
    """Refuse to write anything that would fail the gate.

    The gate wants UTF-8 text of 1 to 200 characters, not only white
    space. The brief wants one line said to a boss, so I also reject
    embedded newlines and stray padding, and I pin the two details
    the joke cannot lose: the forwarded report and the one-word
    question sitting on top of it.
    """
    assert 1 <= len(line) <= MAX_CHARS, "line outside 1-200 char gate"
    assert line.strip(), "line must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "line must be one line"
    assert line == line.strip(), "line has leading/trailing whitespace"
    assert "Thoughts?" in line, "the boss's one-word question must stay"
    assert "report" in line, "the forwarded report is the exact moment"


def main(argv):
    check_line(LINE)
    path = output_path(argv)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)

    data = (LINE + "\n").encode("utf-8")
    assert data.endswith(b"\n") and not data.endswith(b"\n\n"), (
        "file must end with exactly one newline"
    )
    with open(path, "wb") as handle:
        handle.write(data)

    # Read the file back and prove the bytes on disk are the line,
    # whole and unchanged, with exactly one line in the file.
    with open(path, "rb") as handle:
        written = handle.read()
    assert written == data, "round-trip mismatch"
    assert written.count(b"\n") == 1, "entry must be exactly one line"
    assert written.decode("utf-8").rstrip("\n") == LINE
    print(written.decode("utf-8"), end="")
    print(f"({len(LINE)} characters, written to {path})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
